# ☕️ Loyalty Points Engine Challenge
#
# RULES:
# • Each whole dollar spent earns 3 points
# • Tiers:
#     < 100 pts   →  Bronze
#     100-499 pts → Silver 
#     ≥ 500 pts   →  Gold
#
# STEPS:
# 1. Define earn_points(price) → returns points for one purchase
# 2. Define tier_label(points) → returns "Bronze" / "Silver" / "Gold"
# 3. Given the hard-coded list `purchases`,
#    loop through it, call earn_points() for each amount,
#    and add the result to total_points.
# 4. After the loop, call tier_label(total_points)
# 5. Print 'Loyalty Summary':
#       • Total dollars spent
#       • Total points earned
#       • Final tier

# Purchase history (e.g., 3.75, 7.20, etc.)
purchases = [3.75, 7.20,9.30]
def earn_points(price):
    point=int(price)*3
    return point
def tier_label(points):
    
    if points< 100 :
        return 'Bronze' 
    elif points>=100 and points<= 499:
        return 'Silver'
    elif points>=500:
        return 'Gold'
total_points=0
total_p=0.00
for p in purchases:
    total_p= total_p+p  
    total_points=total_points+earn_points(p)

print(f'loyalty summoray its {tier_label(total_points)}')
print(f'total point eraned its {total_points}')
print(f'Total dollars spent {total_p}')