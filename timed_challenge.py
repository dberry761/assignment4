# Pick one question from timed_challenge.txt
# Paste the question as a comment below 
#3. Remove Duplicates (Keep Order)
#Return the values in the order they first appeared, without duplicates.
#Input: ["apple", "banana", "apple", "kiwi", "banana"]
#Output: ["apple", "banana", "kiwi"]

# Set a timer for 30 minutes and complete the question!

def remove_duplicates_keep_order(items):
    seen = set()
    result = []
    for item in items:
        if item not in seen:
            seen.add(item)
            result.append(item)
    return result

print (remove_duplicates_keep_order(["apple", "banana", "apple", "kiwi", "banana"]))

# The reason I chose the combination of a set and a list to solve this problem is because the list preserves the order in which items first appear while the set allows for fast duplicate detection. Each time I iterate through the input list, I check whether the item has already been seen by looking it up in the set. If it hasn't been seen, I add it to both the set and the result list. 