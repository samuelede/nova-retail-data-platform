from functools import reduce


def scale_data(df, multiplier):
    """Duplicate a DataFrame 'multiplier' times to simulate larger volumes.

    multiplier=1 returns the original data unchanged.
    Used to demonstrate distributed processing on bigger workloads.
    """
    dfs = [df] * multiplier

    return reduce(lambda x, y: x.union(y), dfs)
