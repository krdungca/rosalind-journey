def dna2rna(input):
  data=input
  data_list=[]
  data_output=[]

  for raw_d in data:
    if raw_d.lower() == "t":
      data_output.append("U")
    else:
      data_output.append(raw_d)
  
  return print("".join(data_output))
