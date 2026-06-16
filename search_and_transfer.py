from user_functions import *

def formatter(requested_time, date):
    search_result_time = search_news_time(requested_time, date)
    for content in search_result_time:
        print(f"\nTitle: {content['title']}\n\nDescription: {content['description']}\n")

print("Search by date:\n")
try:
    date = int(input("Enter the date: "))
    month = int(input("Enter the month: "))
    year = int(input("Enter the year: "))

except:
    print('Please enter a vaild function to perform a operation, use Integers 1 or 2')

try:
    search_result = search_news_date(date, month, year)
    date = search_result['date']
    data = search_result['result']

except KeyError:
    print('Please enter a valid date!')

status_code = search_result['status_code']

if status_code == 200:
    for i in data:
        for content in data[i]:
            print(f"Title: {content['title']}\n\nDescription: {content['description']}\n\n")

    while True:
        try:
            filter_by_time = int(input('Do you want to filter it by time or copy a specific time frame?:\n1. yes\n2. no\n: (1 or 2) '))

            if filter_by_time == 1:
                time_frames = list(data.keys())
                
                print('Time frames')
                count = 1
                for time in time_frames:
                    print(f"{count}. {time}")
                    count += 1
                
                requested_time = int(input('Enter your time frame: (like -> 1, 2, 3) '))

                formatter(requested_time, date)

                try:
                    ch = int(input('Do you want to copy it to separate file? (1. yes or 2. no): '))

                    if ch == 1:
                        name = input('Enter a unique name: ')
                        if not os.path.exists(f'{name}_{date}.txt'):
                            data_ = search_news_time(requested_time, date)
                            copy_to_newFile(date,data_ , name)
                            print('your file is successfully copied!')
                        else:
                            print('Name already exist!')
                    
                    elif ch == 2:
                        print('bye bye!')
                        break

                    else:
                        print('Invalid operation, please enter integer 1 or 2')

                except ValueError:
                    print('Please enter a vaild function to perform a operation, use Integers 1 or 2')

            elif filter_by_time == 2:
                print('bye bye')
                break

            else:
                print('Invalid operation, please enter integer 1 or 2')

        except ValueError:
            print('Please enter a vaild function to perform a operation, use Integers 1 or 2')
            

elif status_code == 404:
    print('File not found please fetch some news first!')