def extract_even_lines():

    f = open('input.txt','r')

    f_data_raw = f.readlines()

    f.close()

    f_data_stripped = []

    for i in range(len(f_data_raw)):
        f_data_stripped.append(f_data_raw[i].strip())
        print(f_data_stripped[i])


    f = open('output.txt', 'w')

    for i in range(len(f_data_stripped)):
        if (i+1)%2 == 0:
            print(f_data_stripped[i], " ----> even! line is extracted")
            f.write(str(f_data_stripped[i]) + '\n')

    f.close()

extract_even_lines()
