# -*- coding: utf-8 -*-
"""
Created on Thu Apr 16 20:50:04 2026

@author: Micha
"""

class employee:
    name = ''
    time = 0
    pay_r = 0
    bonus_r = 0
    
    def gross_pay(self):
        if self.time <= 40:
            gross_pay = self.pay_r * self.time
        else:
            gross_pay = self.bonus_r * self.time
        return gross_pay
    
employee1 = employee()

employee1.name = 'Mike'
employee1.time = 35
employee1.pay_r = 35
employee1.bonus_r = 45

print(f'Name: {employee1.name}')
print(f'Gross pay: {employee1.gross_pay(): .2f}')

employee2 = employee()

employee2.name = 'Nat'
employee2.time = 42
employee2.pay_r = 35
employee2.bonus_r = 45

print(f'Name: {employee2.name}')
print(f'Gross pay: {employee2.gross_pay(): .2f}')