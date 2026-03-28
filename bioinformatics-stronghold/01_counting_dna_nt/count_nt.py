def count_nt(input):
  data=input
  data_list=[]
  data_dict={}

  for raw_d in data:
    data_list.append(raw_d)

  for item in data_list:
    if item in data_dict:
      #yung value ng item (key), will be assigned kung ano man ang result value ng data_dict[item] then + 1
      data_dict[item] = data_dict[item]+1
    else:
      data_dict[item]= 1

  sorted_dict = dict(sorted(data_dict.items()))

  for val in sorted_dict.values():
    print(val, end=" ")

  return 



input_data = input("Input data: ")
count_nt(input_data)
