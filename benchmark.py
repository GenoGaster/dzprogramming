

    )
    res
    result = result.drop(
        columns=["prompt_tokens", "completion_tokens"]
    )
    result = result.sort_values("total_tokens")
    return result


if __name__ == "__main__":
    data = pd.read_csv("data/benchmark.csv")
    print(prepare_benchmark(data))
