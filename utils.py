import math
import statistics
import itertools

def cal_mean_sd(l1):
    return statistics.mean(l1), statistics.pstdev(l1)



def calculate_transition_prob(l1, l2, l3):
    print("-----------------------")
    states = list(zip(l1, l2, l3))
    for index, each_list in enumerate(states):
        combined_list = list(itertools.chain.from_iterable(each_list))
        avg_num_of_data_points_per_state = len(combined_list)/3
        transition_prob = 1 / avg_num_of_data_points_per_state
        s_p = 1 - transition_prob
        # print(avg_num_of_data_points_per_state, transition_prob, s_p)
        # print("Prior C",index+1, ": ", transition_prob)
        print("Self ", index, "->", index, ":", s_p)
        print("Transition ",index, "->", index+1,": ", transition_prob)





def update_frames(initial_states_1, mean_sd):
    # print("---------------")
    # print("Original: ", initial_states_1)
    new_list = list.copy(initial_states_1)
    # [[36, 44], [52, 56], [49, 44]]
    if len(new_list[0]) > 1:
        each_element = new_list[0][len(new_list[0]) - 1]
        value1 = abs(each_element - mean_sd[0][0]) / mean_sd[0][1]
        value2 = abs(each_element - mean_sd[1][0]) / mean_sd[1][1]
        if value2 < value1:
            new_list[0].remove(each_element)
            new_list[1].insert(0, each_element)
            # print(value2, value1, "Moving frm list 1 to list 2")


    if len(new_list[1]) > 1:
        each_element = new_list[1][0]
        value1 = abs(each_element - mean_sd[0][0]) / mean_sd[0][1]
        value2 = abs(each_element - mean_sd[1][0]) / mean_sd[1][1]
        # value3 = abs(each_element - mean_sd[2][0]) / mean_sd[2][1]
        if value1 < value2:
            new_list[1].remove(each_element)
            new_list[0].append(each_element)
            # print(value1, value2, "Moving frm list 1 to list 2")

    if len(new_list[1]) > 1:
        each_element = new_list[1][len(new_list[1]) - 1]
        value2 = abs(each_element - mean_sd[1][0]) / mean_sd[1][1]
        value3 = abs(each_element - mean_sd[2][0]) / mean_sd[2][1]
        if value3 < value2:
            # print(each_element, "Belongs to list 1")
            new_list[1].remove(each_element)
            new_list[2].insert(0, each_element)



    if len(new_list[2]) > 1:
        each_element = new_list[2][0]
        value1 = abs(each_element - mean_sd[1][0]) / mean_sd[1][1]
        value2 = abs(each_element - mean_sd[2][0]) / mean_sd[2][1]
        if value1 < value2:
            new_list[2].remove(each_element)
            new_list[1].append(each_element)


    # print("Updated list: ", new_list)

    return new_list



def identify_state(initial_states_1, initial_states_2, initial_states_3):
    # calculate mean and sd of 3 states based on initial states
    states = list(zip(initial_states_1, initial_states_2, initial_states_3))
    # print(states)
    mean_sd = []
    for each_list in states:
        combined_list = list(itertools.chain.from_iterable(each_list))
        mean, sd = cal_mean_sd(combined_list)
        # print(mean, sd)
        mean_sd.append([mean, sd])


    new_lists = [initial_states_1, initial_states_2, initial_states_3]

    updated_lists = []
    for each_list in new_lists:
        updated_list = update_frames(each_list, mean_sd)
        updated_lists.append(updated_list)

    updated_mean = []
    states1 = list(zip(updated_lists[0], updated_lists[1], updated_lists[2]))
    for each_list in states1:
        combined_list = list(itertools.chain.from_iterable(each_list))
        mean, sd = cal_mean_sd(combined_list)
        updated_mean.append([mean, sd])

    if mean_sd == updated_mean:
        # print("*******************")
        print("Old metrics: ", mean_sd)
        print("New Metrics: ", updated_mean)
        print(updated_lists)
        print("*******************")
        calculate_transition_prob(updated_lists[0], updated_lists[1], updated_lists[2])
        return

    identify_state(updated_lists[0], updated_lists[1], updated_lists[2])








# initial_states_1 = [[36, 44], [52, 56], [49, 44]]
# initial_states_2 = [[42, 46, 54],[62, 68, 65],[	60, 56]]
# initial_states_3 = [[42, 40, 41],[43, 52, 55],[59, 60, 55, 47]]
# # print(initial_states_1)
# # print(initial_states_2)
# # print(initial_states_3)
# # calculate_transition_prob(initial_states_1, initial_states_2, initial_states_3)
# identify_state(initial_states_1, initial_states_2, initial_states_3)
#
print("------------------CAR--------------")
initial_states_1 = [[47, 39, 32],[34, 36, 42], [42, 42, 34, 25]]
initial_states_2 = [[35, 35, 43], [46, 52, 52], [56, 49, 45]]
initial_states_3 = [[28, 35, 46], [46, 48, 43], [43, 40]]
# print(initial_states_1)
# print(initial_states_2)
# print(initial_states_3)
# calculate_transition_prob(initial_states_1, initial_states_2, initial_states_3)
identify_state(initial_states_1, initial_states_2, initial_states_3)
#
# print("------------------HOUSE--------------")
# initial_states_1 = [[37, 36, 32, 26, 26],[25, 23, 22, 21, 39], [48, 60, 70, 74, 77]]
# initial_states_2 = [[50, 50, 49, 47, 39], [39, 38, 38, 50, 56], [61, 67, 67, 67, 67]]
# initial_states_3 = [[45, 43, 44, 43, 40], [35, 36, 37, 39, 45], [60, 68, 66, 72, 72, 75]]
# # print(initial_states_1)
# # print(initial_states_2)
# # print(initial_states_3)
# # calculate_transition_prob(initial_states_1, initial_states_2, initial_states_3)
# identify_state(initial_states_1, initial_states_2, initial_states_3)

l1 = [[[36, 44], [52, 56], [49, 44]], [[42, 46], [54, 62, 68, 65, 60], [56]], [[42, 40, 41, 43], [52], [55, 59, 60, 55, 47]]]
l2 = [[[47, 39, 32, 34, 36], [42], [42, 42, 34, 25]], [[35, 35], [43], [46, 52, 52, 56, 49, 45]], [[28, 35], [46], [46, 48, 43, 43, 40]]]
l3 = [[[37], [36, 32, 26, 26, 25, 23, 22, 21, 39, 48], [60, 70, 74, 77]], [[50, 50, 49, 47], [39, 39, 38, 38, 50], [56, 61, 67, 67, 67, 67]], [[45, 43, 44, 43], [40, 35, 36, 37, 39, 45], [60, 68, 66, 72, 72, 75]]]

# lists = [l1, l2, l3]
# for each_list_1 in lists:
#     print(each_list_1)
#     states = list(zip(*each_list_1))
#     for index, each_list in enumerate(states):
#         combined_list = list(itertools.chain.from_iterable(each_list))
#         # print(len(combined_list), combined_list)
#         print(index+1, len(combined_list)/97)