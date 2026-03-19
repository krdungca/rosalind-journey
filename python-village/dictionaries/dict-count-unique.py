
def dict_prob(dataset):
    dataset_split=dataset.split()
    dict_dataset={}

    for i in dataset_split:
        if i in dict_dataset:
            dict_dataset[i]=dict_dataset[i] + 1
        else:
            dict_dataset[i]=1
    
    for d in dict_dataset:
        print(d,dict_dataset[d])
 
try:
    input_data = str(input("Input data: "))
    dict_prob(input_data)

except ValueError:
    print("Error: Please enter valid data.")
