def email_check(email):
    if '@' not in email:
        return False
    at_index = email.find('@')
    if at_index == 0:
        return False
    g = email[at_index + 1:]
    if '.' not in g:
        return False
    return True

print(email_check('john@gmail.com'))  
print(email_check('@lily.mail.ru'))    
print(email_check('ali.hotmail.ru')) 