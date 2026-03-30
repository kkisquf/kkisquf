def find_common_participants(group_1, group_2, splitter=","):
    group1 = group_1.split(splitter)
    group2 = group_2.split(splitter)

    result = []

    for name in group1:
        if name in group2:
            result.append(name)

    result.sort()
    return result

participants_first_group = "Иванов|Петров|Сидоров"
participants_second_group = "Петров|Сидоров|Смирнов"

print(find_common_participants(participants_first_group, participants_second_group))