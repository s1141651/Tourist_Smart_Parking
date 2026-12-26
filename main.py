print("Hello! 智慧停車場")
print("程式開始執行！")

import json
from datetime import datetime
from math import ceil

TOTAL_SLOTS = 10

parking_lot = []
parking_history = []

def load_history():
    global parking_history

    try:
        with open("parking_history.json", "r", encoding="utf-8") as file:
            parking_history = json.load(file)

    except (FileNotFoundError, json.JSONDecodeError):
        parking_history = []
   
  
def save_history():
    with open("parking_history.json", "w", encoding="utf-8") as file:
        json.dump(parking_history, file, ensure_ascii=False, indent=4)
  

def show_menu():
    print("\n========== 智慧停車場 ==========")
    print("1. 查看停車位")
    print("2. 車輛進場")
    print("3. 車輛離場")
    print("4. 查詢車輛")
    print("5. 查看停車紀錄")
    print("6. 離開系統")
    print("================================")


def show_parking():
    print("\n========== 停車位資訊 ==========")
    print("總車位：", TOTAL_SLOTS)
    print("已使用：", len(parking_lot))
    print("剩餘車位：", TOTAL_SLOTS - len(parking_lot))

    print("\n目前停放的車輛：")

    if len(parking_lot) == 0:
        print("目前沒有車輛")
    else:
        for car in parking_lot:
            print("----------------------")
            print("停車位：", car["slot"])
            print("車牌：", car["plate"])
            print("進場時間：", car["entry_time"])



def check_license_plate(plate):
    plate = plate.strip().upper()

    if len(plate) < 2:
        print("車牌號碼格式錯誤！")
        return False

    return True

def car_enter():
    print("\n========== 車輛進場 ==========")

    if len(parking_lot) >= TOTAL_SLOTS:
        print("停車場已滿，無法進場！")
        return

    plate = input("請輸入車牌號碼：")
    plate = plate.strip().upper()

    if not check_license_plate(plate):
        return

    for car in parking_lot:
        if car["plate"] == plate:
            print("此車輛已經在停車場內！")
            return

    used_slots = [car["slot"] for car in parking_lot]

    for slot in range(1, TOTAL_SLOTS + 1):
        if slot not in used_slots:

            entry_time = datetime.now().strftime(
                "%Y-%m-%d %H:%M:%S"
            )

            car = {
                "plate": plate,
                "slot": slot,
                "entry_time": entry_time
            }

            parking_lot.append(car)

            print("車輛進場成功！")
            print("停車位：", slot)
            print("車牌：", plate)
            print("進場時間：", entry_time)
            return




def car_exit():
    print("\n========== 車輛離場 ==========")

    plate = input("請輸入車牌號碼：")
    plate = plate.strip().upper()

    for car in parking_lot:
        if car["plate"] == plate:


            entry_time = datetime.strptime(
                car["entry_time"], "%Y-%m-%d %H:%M:%S"
            )

            exit_time = datetime.now()
            parking_minutes = (exit_time - entry_time).total_seconds() / 60

            parking_hours = max(1, ceil(parking_minutes / 60))

            fee = parking_hours * 30

            print("\n========== 停車費用 ==========")
            print("車牌：", car["plate"])
            print("停車位：", car["slot"])
            print("停車時間：", round(parking_minutes, 1), "分鐘")
            print("計費時數：", parking_hours, "小時")
            print("停車費用：", fee, "元")

            record = {
                "plate": car["plate"],
                "slot": car["slot"],
                "entry_time": car["entry_time"],
                "exit_time": exit_time.strftime("%Y-%m-%d %H:%M:%S"),
                "fee": fee
            }

        parking_history.append(record)
        save_history()
        parking_lot.remove(car)

        print("車輛已成功離場！")
        return

    print("查無此車牌！")




def search_car():
    plate = input("請輸入要查詢的車牌：")
    plate = plate.strip().upper()

    for car in parking_lot:
        if car["plate"] == plate:
            print("找到車輛！")
            print("車牌：", car["plate"])
            return

    print("查無此車輛！")

def show_history():
    print("\n========== 停車歷史紀錄 ==========")

    if len(parking_history) == 0:
        print("目前沒有停車紀錄")
        return

    for record in parking_history:

        print("----------------------")
        print("車牌：", record["plate"])
        print("停車位：", record["slot"])
        print("進場時間：", record["entry_time"])
        print("離場時間：", record["exit_time"])
        print("停車費用：", record["fee"], "元")

    print("----------------------")
    print("總紀錄數：", len(parking_history))

load_history()

while True:
    
    show_menu()

    choice = input("請選擇功能 (1-6)：")

    if choice == "1":
        show_parking()

    elif choice == "2":
        car_enter()

    elif choice == "3":
        car_exit()

    elif choice == "4":
        search_car()

    elif choice == "5":
        show_history()

    elif choice == "6":
        print("感謝使用智慧停車場系統！")
        break

    else:
        print("輸入錯誤，請重新選擇！")