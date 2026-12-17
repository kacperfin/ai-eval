from pathlib import Path

import polars as pl

from config import DATASET_PATH


def get_cti_rcm(save_to: None | Path = None):
    df = pl.read_csv(
        "hf://datasets/AI4Sec/cti-bench/cti-rcm.tsv", separator="\t"
    ).with_row_index()

    if save_to:
        df.write_parquet(save_to)

    return df


if __name__ == "__main__":
    get_cti_rcm(DATASET_PATH / "cti_rcm.parquet")
