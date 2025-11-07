# 🛂 Access Control Scanner Challenge
#
# 1. Create a set of revoked badge numbers.
# 2. Create two empty lists: "approved" and "denied".
# 3. Start a loop to collect visitor info:
#    - Ask for the visitor's name (or type "done" to finish).
#    - If the name is "done", exit the loop.
#    - Otherwise, ask for their badge number.
#    - Check if the badge is revoked:
#        • If revoked: add the name to "denied" and display "ACCESS DENIED".
#        • If not: add the name to "approved" and display "ACCESS GRANTED".
# 4. Print the final "Access Summary" for "✅ Approved Visitors" & "⛔️ Denied Visitors":
#    - Sort both lists alphabetically.
#    - Display the total number of approved and denied visitors. 
revoked_badges={1,2,3,4,5}
approved=[]
denied=[]
while True:
    name=input('enter your name or type \'done\' to exist ')
    if name != 'done':
        badge=int(input('enter your badge number '))
        if badge in revoked_badges:
            denied.append(name)
            print('ACCESS DENIED')
        else:
            approved.append(name)
            print('ACCESS GRANTED')
    else:
        total =len(denied) + len(approved)
        if total==0 :
            print('no one have used the system')
        else:
            print(f'Access Summary is with total of {total } ')
            approved.sort()
            denied.sort()
            print(f'the aproved total its {len(approved)} and they are   {approved}')
            print(f'the denied total its {len(denied)} and they are   {denied}')
