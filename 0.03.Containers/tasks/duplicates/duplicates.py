def duplicates(pairs: list[tuple[str, str]]) -> list[frozenset[str]]:
    groups: list[set[str]] = []

    for pair in pairs:
        p1, p2 = pair
        item_index = -1
        deleted = 0
        found_group = False

        for group_index, group in enumerate(groups):
            if p1 in group or p2 in group:
                if item_index == -1:
                    item_index = group_index
                    groups[item_index].add(p1)
                    groups[item_index].add(p2)

                else:
                    for item in groups[group_index]:
                        groups[item_index].add(item)
                    groups.pop(group_index - deleted)
                    deleted += 1
                found_group = True

        if not found_group:
            groups.append({p1, p2})

    return sorted([frozenset(x) for x in groups], key=sorted)
