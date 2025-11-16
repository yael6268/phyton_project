num_list=[1,5,8,7,4,5,6,1]
def analyze_list(num_list):
    my_set=set()
    my_set=set(num_list)
    print( my_set)
    c=0
    max=0
    min=100
    for i in my_set:
        c+=i
        if (i>max):
            max=i
        if(i<min):
            min=i

    avg=c/len(my_set)
    print(avg,max,min)

my_dic={"one":my_set,"avg"}




analyze_list(num_list)