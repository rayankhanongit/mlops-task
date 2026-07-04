import argparse
import json
import logging
import os
import time

import numpy as np
import pandas as pd
import yaml


def setup_logger(log_file):
    """Configure logging."""
    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
    return logging.getLogger(__name__)


def load_config(config_path):
    """Load and validate YAML configuration."""

    with open(config_path, "r") as file:
        config = yaml.safe_load(file)

    required_keys = ["seed", "window", "version"]

    for key in required_keys:
        if key not in config:
            raise ValueError(f"Missing required config key: {key}")

    return config


def load_dataset(input_path):
    """Load and validate CSV dataset."""

    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Input file '{input_path}' not found.")

    df = pd.read_csv(input_path)

    if df.empty:
        raise ValueError("CSV file is empty.")

    if "close" not in df.columns:
        raise ValueError("Required column 'close' not found.")

    return df


def process_data(df, window):
    """Compute rolling mean and generate signals."""

    df["rolling_mean"] = df["close"].rolling(window=window).mean()

    df["signal"] = (
        df["close"] > df["rolling_mean"]
    ).astype(int)

    return df


def create_metrics(df, version, seed, latency_ms):
    """Generate metrics dictionary."""

    signal_rate = df["signal"].mean()

    return {
        "version": version,
        "rows_processed": len(df),
        "metric": "signal_rate",
        "value": round(signal_rate, 4),
        "latency_ms": latency_ms,
        "seed": seed,
        "status": "success"
    }


def save_metrics(metrics, output_file):
    """Write metrics to JSON."""

    with open(output_file, "w") as file:
        json.dump(metrics, file, indent=4)


def main():

    parser = argparse.ArgumentParser(
        description="MLOps Technical Assessment"
    )

    parser.add_argument("--input", required=True)
    parser.add_argument("--config", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--log-file", required=True)

    args = parser.parse_args()

    logger = setup_logger(args.log_file)

    logger.info("=" * 40)
    logger.info("Job Started")
    logger.info("=" * 40)

    print(f"Input File : {args.input}")
    print(f"Config File: {args.config}")
    print(f"Output File: {args.output}")
    print(f"Log File   : {args.log_file}")

    version = "unknown"

    try:

        config = load_config(args.config)

        seed = config["seed"]
        window = config["window"]
        version = config["version"]

        np.random.seed(seed)

        logger.info("Configuration loaded successfully")

        start = time.perf_counter()

        df = load_dataset(args.input)

        logger.info(f"Rows Loaded : {len(df)}")

        print(f"Rows Loaded : {len(df)}")

        df = process_data(df, window)

        logger.info("Rolling mean computed")

        logger.info("Signals generated")

        latency_ms = round(
            (time.perf_counter() - start) * 1000
        )

        metrics = create_metrics(
            df,
            version,
            seed,
            latency_ms
        )

        save_metrics(
            metrics,
            args.output
        )

        logger.info("Metrics saved successfully")

        print("\nFinal Metrics\n")

        print(json.dumps(metrics, indent=4))

        logger.info("Job Finished Successfully")

    except Exception as e:

        logger.exception("Execution Failed")

        error_metrics = {
            "version": version,
            "status": "error",
            "error_message": str(e)
        }

        save_metrics(
            error_metrics,
            args.output
        )

        print(json.dumps(error_metrics, indent=4))


if __name__ == "__main__":
    main()