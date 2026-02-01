"""
Event Impact Modeling Engine
Quantifies how events (policies, launches, infrastructure) affect financial inclusion indicators
with evidence-based magnitudes and lag structures
"""

import pandas as pd
import numpy as np
from pathlib import Path
from typing import Dict, List, Tuple
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class EventImpactModel:
    """
    Models event impacts on financial inclusion indicators using:
    1. Direct impact links from enriched dataset
    2. Comparable country evidence for unobserved impacts
    3. Lag structures based on event type (immediate vs delayed)
    """

    # Event type → typical lag (months) mapping
    LAG_STRUCTURE = {
        "product_launch": 3,  # Registration spike immediate; usage after 3mo
        "market_entry": 4,  # Competitor entry drives adoption
        "policy": 12,  # Regulatory changes take time to materialize
        "infrastructure": 18,  # 4G/agent networks need time to reach users
        "milestone": 6,  # Psychological tipping points
        "partnership": 9,  # Ecosystem effects build gradually
        "pricing": 2,  # Price changes drive immediate behavior shifts
        "default": 12,  # Conservative default for unknown types
    }

    # Comparable country evidence base (GSMA, World Bank studies)
    COMPARABLE_EVIDENCE = {
        "telebirr_launch": {
            "countries": ["Kenya (M-Pesa 2007)", "Ghana (MTN Mobile Money 2009)"],
            "impact": "+15pp mobile money accounts within 24mo",
            "caveat": "Ethiopia started from near-zero base (unlike Kenya)",
        },
        "interoperability": {
            "countries": ["Ghana (2018)", "Tanzania (2020)"],
            "impact": "+3.5-5.5pp digital payment usage within 12mo",
            "caveat": "Requires merchant infrastructure to realize full impact",
        },
        "qr_merchant_expansion": {
            "countries": ["India (UPI 2016)", "Bangladesh (bKash QR 2021)"],
            "impact": "+2-4pp merchant payment adoption within 9mo",
            "caveat": "Depends on consumer awareness campaigns",
        },
    }

    def __init__(self, enriched_dataset_path: str):
        self.dataset_path = Path(enriched_dataset_path)
        self.df = self._load_and_clean()
        self.impact_matrix = None
        self._build_impact_matrix()

    def _load_and_clean(self) -> pd.DataFrame:
        """Load enriched dataset with type safety"""
        df = pd.read_csv(self.dataset_path)
        df["value_numeric"] = (
            pd.to_numeric(df["value_numeric"], errors="coerce")
            .fillna(0)
            .astype("float64")
        )
        df["observation_date"] = pd.to_datetime(df["observation_date"], errors="coerce")
        return df

    def _build_impact_matrix(self) -> pd.DataFrame:
        """
        Build event-indicator association matrix from impact_link records

        Returns:
            DataFrame with events as rows, indicators as columns, values = impact magnitude (pp)
        """
        # Extract observations, events, and impact links
        observations = self.df[self.df["record_type"] == "observation"].copy()
        events = self.df[self.df["record_type"] == "event"].copy()
        impact_links = self.df[self.df["record_type"] == "impact_link"].copy()

        if impact_links.empty:
            logger.warning("No impact_link records found. Matrix will be empty.")
            self.impact_matrix = pd.DataFrame()
            return self.impact_matrix

        # Get unique events and indicators
        event_ids = events["record_id"].unique()
        indicators = observations["indicator_code"].dropna().unique()

        # Initialize matrix
        matrix = pd.DataFrame(0.0, index=event_ids, columns=indicators)

        # Populate matrix from impact links
        for _, link in impact_links.iterrows():
            parent_id = link["parent_id"]
            indicator = link["related_indicator"]
            magnitude = link["impact_magnitude"]
            direction = link["impact_direction"]

            if parent_id in matrix.index and indicator in matrix.columns:
                sign = 1 if direction == "positive" else -1
                matrix.loc[parent_id, indicator] = sign * magnitude

        self.impact_matrix = matrix
        logger.info(
            f"✓ Built impact matrix: {matrix.shape[0]} events × {matrix.shape[1]} indicators"
        )
        return matrix

    def get_event_lag(self, event_id: str) -> int:
        """Get lag (months) for an event based on its category"""
        event_row = self.df[
            (self.df["record_type"] == "event") & (self.df["record_id"] == event_id)
        ]

        if event_row.empty:
            return self.LAG_STRUCTURE["default"]

        category = event_row["category"].values[0]
        return self.LAG_STRUCTURE.get(category, self.LAG_STRUCTURE["default"])

    def simulate_impact(
        self, event_id: str, indicator: str, months_after: int
    ) -> float:
        """
        Simulate impact of an event on an indicator at a given time horizon

        Args:
            event_id: Event record_id (e.g., 'EVT_0001')
            indicator: Indicator code (e.g., 'ACC_OWNERSHIP')
            months_after: Months after event date

        Returns:
            Estimated impact in percentage points
        """
        if self.impact_matrix is None or self.impact_matrix.empty:
            return 0.0

        if (
            event_id not in self.impact_matrix.index
            or indicator not in self.impact_matrix.columns
        ):
            return 0.0

        base_impact = self.impact_matrix.loc[event_id, indicator]
        if base_impact == 0:
            return 0.0

        # Apply lag decay function: impact builds gradually after lag period
        lag_months = self.get_event_lag(event_id)

        if months_after < lag_months:
            # Before lag period: minimal impact
            return base_impact * (months_after / lag_months) * 0.2
        else:
            # After lag period: impact approaches full magnitude with saturation
            months_post_lag = months_after - lag_months
            saturation = 1 - np.exp(
                -months_post_lag / 12
            )  # 12-month saturation half-life
            return base_impact * saturation

    def validate_against_history(
        self,
        event_id: str,
        indicator: str,
        observed_change: float,
        observation_months: int,
    ) -> Dict:
        """
        Validate model prediction against actual observed change

        Args:
            event_id: Event to validate
            indicator: Indicator affected
            observed_change: Actual pp change observed
            observation_months: Months after event when change observed

        Returns:
            Dictionary with prediction, error, and assessment
        """
        predicted = self.simulate_impact(event_id, indicator, observation_months)
        absolute_error = abs(predicted - observed_change)
        relative_error = (
            absolute_error / abs(observed_change) if observed_change != 0 else np.inf
        )

        # Assessment thresholds
        if relative_error < 0.25:
            assessment = "Strong alignment"
        elif relative_error < 0.5:
            assessment = "Moderate alignment (within expected uncertainty)"
        else:
            assessment = "Weak alignment (requires model refinement)"

        return {
            "event_id": event_id,
            "indicator": indicator,
            "predicted_impact": predicted,
            "observed_impact": observed_change,
            "absolute_error": absolute_error,
            "relative_error": relative_error,
            "assessment": assessment,
            "observation_months": observation_months,
        }

    def export_matrix(self, output_path: str) -> None:
        """Export impact matrix to CSV"""
        if self.impact_matrix is not None and not self.impact_matrix.empty:
            self.impact_matrix.to_csv(output_path)
            logger.info(f"✓ Exported impact matrix to {output_path}")
        else:
            logger.warning("Cannot export empty impact matrix")
