"""
Constraints Templates
"""
import re
# The trace starts with the activity provided.
def Initial(A):
    return f'^{re.escape(A)}'
# The trace ends with the activity provided.
def Final(A):
    return f'{re.escape(A)}$'
# The activity provided occurs atmost one time.
def Atmost_Once(A):
    return fr'^(?!.*{re.escape(A)}.*{re.escape(A)})'
# The activity provided occurs atleast one time.
def Atleast_Once(A):
    return f'^.*{re.escape(A)}.*$'
# The activity provided never occurs.
def Never(A):
    return f'^(?!.*{re.escape(A)})'
# Activity A always comes before Activity B.
def Comes_Before(A, B):
    return f'{re.escape(A)}.*{re.escape(B)}'

# Activity A always comes before activity B,
# and no other activity B can take place if activity A does not happen before.
def Always_Comes_Before(A, B):
    return f'^(?!.*{re.escape(B)}.*{re.escape(A)}).*{re.escape(A)}.*{re.escape(B)}.*$'
# Activity A happens right before each time Activity B takes place.
def Right_Before(A, B):
    return f'{re.escape(A)}{re.escape(B)}'
# Activity B also takes place in the event that activity A takes place.
def Dependency(A, B):
    return f'{re.escape(A)}.*{re.escape(B)}.*'
# Activities A and B happen in sequence, if activity A takes place.
def Sequntial_Dependency(A, B):
    return f'^.*{re.escape(A)}.*{re.escape(B)}.*$'

# Activity B happens after each instance of activity A, with no additional activity A taking place in between.
def Strict_Dependency(A, B):
    return fr'^(?!.*{re.escape(A)}.*{re.escape(B)}.*{re.escape(A)}).*{re.escape(A)}[^{re.escape(A)}]*{re.escape(B)}.*$'

# Activity B happens right away after each time activity A takes place.
def Strict_Sequential_Dependency(A, B):
    return f'{re.escape(A)}{re.escape(B)}'

# Activity A only takes place if and when Activity B comes after it.
def Succession(A, B):
    return f'{re.escape(A)}(?=.*{re.escape(B)})'
# Activity B and activity A both take place if and only if the latter comes first
# and they switch roles during the act.
def Alternative_Succession(A, B):
    return f'^({re.escape(A)}{re.escape(B)}|{re.escape(B)}{re.escape(A)})*$'
# Activity A and activity B both occur if and only if the latter immediately follow the former
def Immediate_Succession(A, B):
    return f'{re.escape(A)}{re.escape(B)}'
# Activity A and activity B cannot occur within one trace
def Choice(A, B):
    return f'^(?!.*{re.escape(A)}.*{re.escape(B)}|.*{re.escape(B)}.*{re.escape(A)})'
# Activity B cannot occur after activity A
def Not_Succession(A, B):
    return f'^(?!.*{re.escape(A)}.*{re.escape(B)}).*'
# Activity A and activity B cannot occur concurrently
def No_Concurrency(A, B):
    return f'(?!.*{re.escape(A)}.*{re.escape(B)}.*{re.escape(A)}|.*{re.escape(B)}.*{re.escape(A)}.*{re.escape(B)}).*'
