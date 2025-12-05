# numbers = [2,3,4,5,6,7,8]
#
# add = map(lambda x:x+1,numbers)
# print(list(add))
# #
# write a program using map function which returns a list of nubmers with their sqaures

# numb = [1, 2, 3, 4, 5]
#
# res = map(lambda x: x ** 2, numb)
# print(list(res))


# nums = [1, 2, 3, 4, 5, 6]
#
# res =filter(lambda x: x%2==0,nums)
# print(list(res))
def convert_names_to_uppercase(names):
    return [name.upper() for name in names]

name_list = ["alice", "bob", "charlie"]
uppercased_names = convert_names_to_uppercase(name_list)
print(uppercased_names)
