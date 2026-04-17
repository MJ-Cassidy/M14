# -*- coding: utf-8 -*-
"""
Created on Thu Apr 16 18:11:56 2026

@author: Micha
"""


class student:
    name_f = ''
    name_l = ''
    district_rate = {'I': 250, 'O': 500, 'G': 250, 'X': 800}
    district_code = ''
    n_credits = 0
    
    def tuition(self):
        rate = self.district_rate[self.district_code]
        tuition = rate * self.n_credits
        return tuition
            

        
#        if self.district == 'I':
#            tuition = 250 * self.n_credits
#        else:
#            tuition = 500 * self.n_credits
#        return tuition

student1 = student()

student1.name_f = 'Michael'
student1.name_l = 'Cassidy'
student1.district_code = 'X'
student1.n_credits = 15

print(f'\nName: {student1.name_f} {student1.name_l}')
print(f'Price of tuition: {student1.tuition(): .2f}')

student2 = student()

student2.name_f = 'Luke'
student2.name_l = 'Bennett'
student2.district_code = 'I'
student2.n_credits = 9

print(f'\nName: {student2.name_f} {student2.name_l}')
print(f'Price of tuition: {student2.tuition(): .2f}')

student3 = student()

student3.name_f = 'Natalia'
student3.name_l = 'Elizabeth'
student3.district_code = 'G'
student3.n_credits = 12

print(f'\nName: {student3.name_f} {student3.name_l}')
print(f'Price of tuition: {student3.tuition(): .2f}')

student4 = student()

student4.name_f = 'Jack'
student4.name_l = 'Stetz'
student4.district_code = 'O'
student4.n_credits = 6

print(f'\nName: {student4.name_f} {student4.name_l}')
print(f'Price of tuition: {student4.tuition(): .2f}')