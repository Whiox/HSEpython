def network(friends: dict[str, set[str]], person: str) -> tuple[list[str], list[str], list[str]]:
    think_who_friends: list[str] = []
    possible_friends: list[str] = []
    thinks_prerson_is_friend: list[str] = []

    think_who_friends = list(friends.get(person, []))

    possible_friends_set: set[str] = {
        friend
        for human in friends
        for friend in friends[human]
        if human in friends[person] and friend not in friends[person] and friend != person
    }

    possible_friends = list(possible_friends_set)

    thinks_prerson_is_friend = [
        human
        for human in friends
        for human_friends in friends[human]
        if person in human_friends and human not in friends[person]
    ]

    return (
        sorted(think_who_friends),
        sorted(possible_friends),
        sorted(thinks_prerson_is_friend),
    )
