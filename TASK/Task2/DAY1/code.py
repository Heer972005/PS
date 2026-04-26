# import csv,sys,datetime
# reader = csv.DictReader(open(r"G:\sem4\PS\TASK\Task2\p00000001-all\presidential_campaign_contributions_dataset.csv"))
# with open(r"G:\sem4\PS\TASK\Task2\p00000001-all\presidential_campaign_contributions_dataset.csv", encoding='latin-1') as f:
#     print(sum(1 for line in f) - 1)
# for row in reader:
#     name = row['cand_nm']
#     datestr = row['contb_receipt_dt']
#     amount = row['contb_receipt_amt']
#     print(','.join([name, datestr, amount]))

# import csv

# with open(r"G:\sem4\PS\TASK\Task2\p00000001-all\presidential_campaign_contributions_dataset.csv", encoding='latin-1') as f:
#     reader = csv.DictReader(f)

#     for i, row in enumerate(reader):
#         if i < 5:
#             print(row)
#         else:
#             break

# import csv
# with open(r"G:\sem4\PS\TASK\Task2\p00000001-all\presidential_campaign_contributions_dataset.csv", encoding='latin-1') as f:
#     reader = csv.DictReader(f)

#     for i, row in enumerate(reader):
#         if i < 5:
#             print(row['cand_nm'], row['contb_receipt_amt'], row['contb_receipt_dt'])
#         else:
#             break
#     print(reader.fieldnames)

# import sys
# import csv
# with file(r"G:\sem4\PS\TASK\Task2\p00000001-all\presidential_campaign_contributions_dataset.csv", 'r') as f: 
#     i = 0
# 	for line in f:
#         if i % 1000 == 0:
#             print line[:-1]
#         i += 1

#         i += 1

#Sampling The Data
#It will print 1 out of every 1000 donations
# import csv

# count = 0
# with open(r"G:\sem4\PS\TASK\Task2\p00000001-all\presidential_campaign_contributions_dataset.csv", encoding='latin-1') as f:
#     reader = csv.DictReader(f)

#     for i, row in enumerate(reader):
#         if i % 1000 == 0:
#             count += 1
#             print(row['cand_nm'], row['contb_receipt_amt'])
# print("Total rows:", count)


# from collections import defaultdict
# import  matplotlib.pyplot as plt
# import csv, sys, datetime

# reader = csv.DictReader(open(r"G:\sem4\PS\TASK\Task2\p00000001-all\presidential_campaign_contributions_dataset.csv", 'r', encoding='latin-1'))
# obamadonations = defaultdict(lambda:0)

# for row in reader:
#     name = row['cand_nm']
#     datestr = row['contb_receipt_dt']
#     amount = float(row['contb_receipt_amt'])
#     date = datetime.datetime.strptime(datestr, '%d-%b-%y')

#     if 'McCain' in name:
#         obamadonations[date] += amount

# # dictionaries 
# sorted_by_date = sorted(obamadonations.items(), key=lambda item: item[0])
# xs,ys = zip(*sorted_by_date)
# plt.plot(xs, ys, label='line 1')
# plt.legend(loc='upper center', ncol = 4)
# plt.savefig('graph2.png')


# import csv
# reader = csv.DictReader(open(r"G:\sem4\PS\TASK\Task2\p00000001-all\presidential_campaign_contributions_dataset.csv", 'r',
#     encoding='latin-1'
# ))

# for row in reader:
#     name = row['cand_nm']
#     datestr = row['contb_receipt_dt']

#     try:
#         amount = float(row['contb_receipt_amt'])
#     except:
#         continue

#     if amount < 0:
#           print(name, datestr, amount)



# from collections import defaultdict
# import matplotlib.pyplot as plt
# import csv, datetime

# # read file
# reader = csv.DictReader(open(
#     r"G:\sem4\PS\TASK\Task2\p00000001-all\presidential_campaign_contributions_dataset.csv",
#     encoding='latin-1'
# ))

# # store donations
# obama = defaultdict(float)
# mccain = defaultdict(float)

# # collect data
# for row in reader:
#     name = row['cand_nm']
    
#     try:
#         amount = float(row['contb_receipt_amt'])
#         date = datetime.datetime.strptime(row['contb_receipt_dt'], '%d-%b-%y')
#     except:
#         continue

#     if 'Obama' in name:
#         obama[date] += amount
#     elif 'McCain' in name:
#         mccain[date] += amount

# # sort by date
# obama_sorted = sorted(obama.items())
# mccain_sorted = sorted(mccain.items())

# # separate x and y
# ox, oy = zip(*obama_sorted)
# mx, my = zip(*mccain_sorted)

# def cumulative(data):
#     total = 0
#     result = []
#     for value in data:
#         total += value
#         result.append(total)
#     return result

# oy_cum = cumulative(oy)
# my_cum = cumulative(my)

# # plot
# plt.figure(figsize=(10,5))
# plt.plot(ox, oy_cum, label='Obama')
# plt.plot(mx, my_cum, label='McCain')

# plt.legend()
# plt.title("Cumulative Donations")
# plt.xlabel("Date")
# plt.ylabel("Total Donations")

# plt.savefig("cumulative_graph.png")
# plt.show()


# from collections import defaultdict
# import matplotlib.pyplot as plt
# import csv, datetime

# reader = csv.DictReader(open(
#     r"G:\sem4\PS\TASK\Task2\p00000001-all\presidential_campaign_contributions_dataset.csv",
#     encoding='latin-1'
# ))

# obama = defaultdict(float)
# mccain = defaultdict(float)

# for row in reader:
#     name = row['cand_nm']
#     memo = row['memo_text']

#     try:
#         amount = float(row['contb_receipt_amt'])
#         date = datetime.datetime.strptime(row['contb_receipt_dt'], '%d-%b-%y')
#     except:
#         continue

#     if memo and "SPOUSE" in memo.upper():
#         if 'Obama' in name:
#             obama[date] += amount
#         elif 'McCain' in name:
#             mccain[date] += amount

# # sort
# obama_sorted = sorted(obama.items())
# mccain_sorted = sorted(mccain.items())

# ox, oy = zip(*obama_sorted) if obama_sorted else ([], [])
# mx, my = zip(*mccain_sorted) if mccain_sorted else ([], [])

# # cumulative
# def cumulative(data):
#     total = 0
#     result = []
#     for v in data:
#         total += v
#         result.append(total)
#     return result

# oy_cum = cumulative(oy)
# my_cum = cumulative(my)
# print("Obama entries:", len(obama))
# print("McCain entries:", len(mccain))
# # plot
# plt.plot(ox, oy_cum, label='Obama - Spouse')
# plt.plot(mx, my_cum, label='McCain - Spouse')
# plt.legend()
# plt.title("Reattribution to Spouse (Cumulative)")
# plt.savefig("spouse_graph.png")
# plt.show()

from collections import defaultdict
import matplotlib.pyplot as plt
import csv, datetime

# read file
reader = csv.DictReader(open(
    r"G:\sem4\PS\TASK\Task2\p00000001-all\presidential_campaign_contributions_dataset.csv",
    encoding='latin-1'
))

# total donations
obama_total = defaultdict(float)
mccain_total = defaultdict(float)

# spouse donations
obama_spouse = defaultdict(float)
mccain_spouse = defaultdict(float)

for row in reader:
    name = row['cand_nm']
    memo = row['memo_text']

    try:
        amount = float(row['contb_receipt_amt'])
        date = datetime.datetime.strptime(row['contb_receipt_dt'], '%d-%b-%y')
    except:
        continue

    # total donations
    if 'Obama' in name:
        obama_total[date] += amount
    elif 'McCain' in name:
        mccain_total[date] += amount

    # spouse filter
    if memo and "SPOUSE" in memo.upper():
        if 'Obama' in name:
            obama_spouse[date] += amount
        elif 'McCain' in name:
            mccain_spouse[date] += amount


# sort
def prepare(data):
    sorted_data = sorted(data.items())
    if not sorted_data:
        return [], []
    x, y = zip(*sorted_data)
    return list(x), list(y)

ox_t, oy_t = prepare(obama_total)
mx_t, my_t = prepare(mccain_total)

ox_s, oy_s = prepare(obama_spouse)
mx_s, my_s = prepare(mccain_spouse)


# cumulative
def cumulative(arr):
    total = 0
    result = []
    for v in arr:
        total += v
        result.append(total)
    return result

oy_t_cum = cumulative(oy_t)
my_t_cum = cumulative(my_t)

oy_s_cum = cumulative(oy_s)
my_s_cum = cumulative(my_s)


def compute_ratio(total_dict, spouse_dict):
    dates = sorted(total_dict.keys())
    ratio = []

    total_sum = 0
    spouse_sum = 0

    for d in dates:
        total_sum += total_dict.get(d, 0)
        spouse_sum += spouse_dict.get(d, 0)

        if total_sum != 0:
            ratio.append(spouse_sum / total_sum)
        else:
            ratio.append(0)

    return dates, ratio
ox, obama_ratio = compute_ratio(obama_total, obama_spouse)
mx, mccain_ratio = compute_ratio(mccain_total, mccain_spouse)
# plot
plt.figure(figsize=(10,5))
plt.plot(ox_t, obama_ratio, label='Obama Ratio')
plt.plot(mx_t, mccain_ratio, label='McCain Ratio')

plt.legend()
plt.title("Spouse Donations Ratio (Cumulative)")
plt.xlabel("Date")
plt.ylabel("Ratio")

plt.savefig("ratio_graph.png")
plt.show()