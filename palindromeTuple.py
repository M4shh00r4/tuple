def palind(tuples):
    end_element = len(tuples) - 1
    start_element = 0
    while(start_element<end_element):
        if(tuples[start_element] != tuples[end_element]):
            return False
        start_element += 1
        end_element -= 1
    return True

tuples = (1,2,3,3,2,1)
if(palind(tuples)):
    print("the tuples is a flip-flop")
else:
    print("The tuples is not a flip-flop")        