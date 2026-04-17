# -*- coding: utf-8 -*-
"""
Created on Thu Apr 16 15:57:54 2026

@author: Micha
"""

class student:
    name_f = ''
    name_l = ''
    district = ''
    n_credits = 0
    
    def tuition(self):
        if self.district == 'I':
            tuition = 250 * self.n_credits
        else:
            tuition = 500 * self.n_credits
        return tuition

student1 = student()

student1.name_f = 'Michael'
student1.name_l = 'Cassidy'
student1.district = 'I'
student1.n_credits = 15

print(f'Name: {student1.name_f} {student1.name_l}')
print(f'Price of tuition: {student1.tuition(): .2f}')

student2 = student()

student2.name_f = 'Luke'
student2.name_l = 'Bennett'
student2.district = '0'
student2.n_credits = 9

print(f'\nName: {student2.name_f} {student2.name_l}')
print(f'Price of tuition: {student2.tuition(): .2f}')