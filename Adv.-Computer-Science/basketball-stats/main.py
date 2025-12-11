with open('teamdata.csv', 'r') as file:
    lines = file.readlines()
    file.close()
    
    header = lines[0].strip().split(',')
    data = [line.strip().split(',') for line in lines[1:]]
    
print(data)