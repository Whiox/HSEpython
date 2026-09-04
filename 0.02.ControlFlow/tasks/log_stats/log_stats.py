def log_stats(path: str) -> tuple[int, int, int, int]:
    stats = [0, 0, 0, 0]

    with open(path) as file:
        for line in file:
            line_data = line.split()

            if not line_data:
                continue

            level = line_data[0]
            stats[0] += 1

            match level:
                case "INFO":
                    stats[3] += 1
                case "WARN":
                    stats[2] += 1
                case "ERROR":
                    stats[1] += 1
                case _:
                    pass

        return (
            stats[0],
            stats[1],
            stats[2],
            stats[3],
        )
