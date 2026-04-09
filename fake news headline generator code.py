import random
import subjects_fake_news   # from different file where list is availabe
import actions_fake_news
import places_fakenews

#start headline generator loop
while True:
    subject= random.choice(subjects_fake_news.subjects)
    action= random.choice(actions_fake_news.actions)
    place= random.choice(places_fakenews.places)

    headline = f"   BREAKING NEWS : {subject} {action} {place}"
    print("\n" + headline)

    user_input = input("\n Do you want another headline ?? (yes/no)").strip().lower()
    if user_input == "no":
        break

print("\n Thanks for using the  FAKE NEWS HEADLINE GENERATOR \n HAVE FUNNN")
