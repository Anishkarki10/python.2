# with open('text.txt','r') as f:
# lst=[]
# a=f.readlines()
# for i in a:
#     c=i.split()
#     lst.append(c[0])
# print(lst)



# with open('a.txt','r') as f:
#     with open('b.txt','w') as f1:
#         for i in f:
#             f1.write(i)
# d=0
# with open('story.txt','r') as f:
#     a=f.readlines()
#     for i in a:
#         c=i.split()
#         d+=1
#         print(f'Line number {d} has {len(c)} words')
# d=1
# with open('story.txt','r') as f:
#     a=f.readlines()
#     for i in a:
#         print(d)
#         d+=1
#     print(f'Total line {d}')

# with open('d.txt','r') as f:
#     with open('e.txt','w') as f1:
#         a=f.readlines()
#         for i in a:
#             if 'python' in i:
#                     f1.write(i)


# with open('num.txt', 'r') as f:
#     with open('fil.txt','w') as a:
#         text=f.read()
#         for i in text:
#             if i.isdigit():
#                 n=int(i)
#                 square=n**2
#                 a.write(str(square) + '\n')
# while True:
#     c=int(input("Enter 1 to exit"))
#     if c==1:
#         break
    
#     with open('mes.txt','a') as f:
#         a=input("Enter a Message : ")
#         f.write(a+'\n')
with open('input.txt','r') as f:
     with open('output.txt','w') as d:
        a=f.readlines()
        for i in a:
            c=i.strip().upper()
            d.write(c+'\n')
