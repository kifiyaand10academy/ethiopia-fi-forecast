"""
Unified Schema Data Loader for Ethiopia Financial Inclusion Project
Handles mixed data types and schema validation with defensive typing
"""

import pandas as pd
import numpy as np
import logging
from pathlib import Path
from typing import Dict, List, Tuple

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class UnifiedDataLoader:
    """Loader for ethiopia_fi_unified_data.csv with strict type handling"""

    VALID_RECORD_TYPES = {"observation", "event", "impact_link", "target"}

    def __init__(self, data_path: str, reference_codes_path: str):
        self.data_path = Path(data_path)
        self.reference_codes_path = Path(reference_codes_path)
        self.df = None
        self.reference_codes = None
        self._load_data()
        self._clean_types()  # CRITICAL FIX: Handle mixed types
        self._validate_schema()

    def _load_data(self) -> None:
        """Load datasets with encoding fallback"""
        try:
            self.df = pd.read_csv(self.data_path, encoding="utf-8")
        except UnicodeDecodeError:
            logger.warning("UTF-8 decode failed, trying latin-1")
            self.df = pd.read_csv(self.data_path, encoding="latin-1")

        self.reference_codes = pd.read_csv(self.reference_codes_path)
        logger.info(f"✓ Loaded {len(self.df)} records")

    def _clean_types(self) -> None:
        """CRITICAL: Fix mixed-type columns that cause comparison errors"""
        # Convert value_numeric to numeric with coercion (invalid values → NaN)
        if "value_numeric" in self.df.columns:
            self.df["value_numeric"] = pd.to_numeric(
                self.df["value_numeric"], errors="coerce"
            )
            logger.info(
                f"✓ Cleaned value_numeric: {self.df['value_numeric'].isna().sum()} invalid values → NaN"
            )

        # Ensure observation_date is datetime
        if "observation_date" in self.df.columns:
            self.df["observation_date"] = pd.to_datetime(
                self.df["observation_date"], errors="coerce"
            )
            logger.info(
                f"✓ Parsed observation_date: {self.df['observation_date'].isna().sum()} invalid dates → NaT"
            )

        # Standardize string columns
        str_cols = [
            "record_type",
            "category",
            "pillar",
            "indicator_code",
            "source_type",
            "confidence",
        ]
        for col in str_cols:
            if col in self.df.columns:
                self.df[col] = self.df[col].astype(str).replace("nan", np.nan)

    def _validate_schema(self) -> None:
        """Validate schema with type-safe checks"""
        required_columns = {
            "record_type",
            "record_id",
            "observation_date",
            "category",
            "pillar",
            "indicator_code",
            "value_numeric",
            "source_type",
            "source_name",
            "confidence",
        }

        missing_cols = required_columns - set(self.df.columns)
        if missing_cols:
            raise ValueError(f"Missing required columns: {missing_cols}")

        # Type-safe event pillar validation (FIXES THE ERROR)
        events = self.df[self.df["record_type"] == "event"].copy()
        # Check if ANY event has non-null pillar WITHOUT triggering type comparison errors
        if events["pillar"].notna().any():
            # Safe check: convert to string first to avoid str/float comparison
            events_with_pillar = events[
                events["pillar"].notna() & (events["pillar"].astype(str) != "nan")
            ]
            if not events_with_pillar.empty:
                logger.warning(
                    f"⚠ {len(events_with_pillar)} event records have pillar assigned. "
                    "Per schema design, pillar should be assigned via impact_link only."
                )

    def get_records_by_type(self, record_type: str) -> pd.DataFrame:
        if record_type not in self.VALID_RECORD_TYPES:
            raise ValueError(f"Invalid record_type: {record_type}")

        df_filtered = self.df[self.df["record_type"] == record_type].copy()

        # Type-safe date conversion
        if "observation_date" in df_filtered.columns:
            df_filtered["observation_date"] = pd.to_datetime(
                df_filtered["observation_date"], errors="coerce"
            )

        return df_filtered

    def get_observations(self) -> pd.DataFrame:
        obs = self.get_records_by_type("observation")
        # Ensure numeric safety for plotting
        obs["value_numeric"] = pd.to_numeric(obs["value_numeric"], errors="coerce")
        return obs

    def get_events(self) -> pd.DataFrame:
        return self.get_records_by_type("event")

    def get_impact_links(self) -> pd.DataFrame:
        return self.get_records_by_type("impact_link")

    def get_targets(self) -> pd.DataFrame:
        return self.get_records_by_type("target")

    def summarize_dataset(self) -> Dict:
        summary = {
            "total_records": len(self.df),
            "record_type_counts": self.df["record_type"].value_counts().to_dict(),
            "temporal_range": {
                "min_date": self.df["observation_date"].min(),
                "max_date": self.df["observation_date"].max(),
            },
            "unique_indicators": self.df[self.df["indicator_code"].notna()][
                "indicator_code"
            ].nunique(),
            "confidence_distribution": self.df["confidence"].value_counts().to_dict(),
            "source_types": self.df["source_type"].value_counts().to_dict(),
        }
        return summary

    def validate_enrichment_record(self, record: Dict) -> Tuple[bool, List[str]]:
        errors = []

        required_fields = [
            "record_id",
            "record_type",
            "observation_date",
            "source_name",
            "source_url",
        ]
        for field in required_fields:
            if field not in record or pd.isna(record[field]):
                errors.append(f"Missing required field: {field}")

        if record.get("record_type") not in self.VALID_RECORD_TYPES:
            errors.append(f"Invalid record_type: {record.get('record_type')}")

        # SAFE pillar validation for events (FIXES THE ERROR)
        if record.get("record_type") == "event":
            pillar_val = record.get("pillar")
            # Only flag if pillar is truly non-null (not NaN/None)
            if (
                pillar_val is not None
                and not pd.isna(pillar_val)
                and str(pillar_val).strip().lower() != "nan"
            ):
                errors.append(
                    "Events must NOT have pillar assigned directly (use impact_link instead)"
                )

        valid_confidence = {"high", "medium", "low"}
        conf_val = str(record.get("confidence", "")).lower().strip()
        if conf_val not in valid_confidence:
            errors.append(
                f"Confidence must be one of {valid_confidence}, got: '{conf_val}'"
            )

        try:
            pd.to_datetime(record.get("observation_date"))
        except Exception as e:
            errors.append(
                f"Invalid date format: {record.get('observation_date')} ({e})"
            )

        return (len(errors) == 0, errors)
