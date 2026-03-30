def dna_compl(input):
  data=input
  data_output=[]
  d_output_str=""

  #creating dictionary for pairing of A<>T , C<>G
  base_pairs = {"A":"T","C":"G","G":"C","T":"A"}

  for org_base in data:
    if org_base in base_pairs:
      data_output.append(base_pairs[org_base])
      
  d_output_str = "".join(data_output)
  d_output_str = d_output_str[::-1]

  return d_output_str
