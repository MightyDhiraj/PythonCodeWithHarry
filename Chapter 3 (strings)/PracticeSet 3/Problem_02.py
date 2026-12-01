# Write a program to fill in a letter template given below with name and date.

# letter ='''
#         Dear <|Name|>,
#         You are selected!
#         <|Date|>
#         '''

# Solution:


letter ='''Dear <|Name|>,
You are selected!
<|Date|>
'''

print(letter.replace("<|Name|>", "Dhiraj").replace("<|Date|>", "01 December 2026"))
#function chaining






