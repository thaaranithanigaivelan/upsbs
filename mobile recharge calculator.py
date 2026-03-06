'''
Class: MobileRecharge

Attributes:
mobile_number – User's phone number f
plan_amount – Price of the selected recharge f
plan_validity – Validity of the plan (in days) f
data_per_day – Data limit per day (in GB)
talktime – Total talktime included f
gst_rate – GST percentage (default = 18%) f

Methods:
1. calculate_gst()f
Calculates GST amount on the recharge plan.
2. calculate_total_amount()f
total amount = plan amount + GST

3. display_plan_details()f
Prints plan details along with:
Validity
Daily data
Talktime
Final price

4. check for another user
'''
import datetime
class MobileRecharge:

    plans = {
        "airtel": {
            299: {"validity": 28, "data_per_day": "1.5GB/day", "talktime": "Unlimited"},
            719: {"validity": 84, "data_per_day": "1.5GB/day", "talktime": "Unlimited"},
            839: {"validity": 84, "data_per_day": "2GB/day", "talktime": "Unlimited"},
            1799: {"validity": 365, "data_per_day": "2GB/day", "talktime": "Unlimited"}
        },
        "jio": {
            249: {"validity": 28, "data_per_day": "1GB/day", "talktime": "Unlimited"},
            666: {"validity": 84, "data_per_day": "1.5GB/day", "talktime": "Unlimited"},
            749: {"validity": 90, "data_per_day": "2GB/day", "talktime": "Unlimited"},
            2999: {"validity": 365, "data_per_day": "2.5GB/day", "talktime": "Unlimited"}
        },
        "vi": {
            199: {"validity": 28, "data_per_day": "1GB/day", "talktime": "Unlimited"},
            839: {"validity": 84, "data_per_day": "2GB/day", "talktime": "Unlimited"},
            901: {"validity": 70, "data_per_day": "3GB/day", "talktime": "Unlimited"},
            3099: {"validity": 365, "data_per_day": "2GB/day", "talktime": "Unlimited"}
        }
    }

    def user_details(self):
        
        while True:
            self.mobile_number = input("Enter 10-digit Mobile Number: ")
            if self.mobile_number.isdigit() and len(self.mobile_number) == 10:
                break
            else:
                print("Invalid mobile number! Please enter exactly 10 digits.")

        self.service_provider = input("Enter Service Provider (airtel/jio/vi): ").lower()
        provider_plans = MobileRecharge.plans[self.service_provider]

        print("\nAvailable Plans:")
        for amount, details in provider_plans.items():
            print("Plan:",amount,"|Validity:",details["validity"],"days","|data:",details["data_per_day"],"|Talktime:",details["talktime"])
        self.plan_amount = int(input("Select Plan Amount: "))
        selected_plan = provider_plans[self.plan_amount]

        self.plan_validity = selected_plan["validity"]
        self.data_per_day = selected_plan["data_per_day"]
        self.talktime = selected_plan["talktime"]

    def calculate_gst(self):
        gst_rate = 0.18
        self.gst = self.plan_amount * gst_rate

    def calculate_total_amount(self):
        self.total_amount = self.plan_amount + self.gst

    def display_plan_details(self):
        print("\n--------- Recharge Successful!!! ---------")
        print("Mobile Number :", self.mobile_number)
        print("Service Provider :", self.service_provider)
        print("Plan Amount :", self.plan_amount)
        print("Validity :", self.plan_validity, "days")
        print("Daily Data :", self.data_per_day)
        print("Talktime :", self.talktime)
        print("GST (18%) :", self.gst)
        print("Final Price :", self.total_amount)
        ttime=datetime.datetime.today()
        print("Date & Time:",ttime)
        ans=input("Do You Want recharge another number (Y/N)").lower()
        if ans=="y":
            k = MobileRecharge()
            k.user_details()
            k.calculate_gst()
            k.calculate_total_amount()
            k.display_plan_details()
        else:
            print("Thanks For Choosing Us!!!")
                



t = MobileRecharge()
t.user_details()
t.calculate_gst()
t.calculate_total_amount()
t.display_plan_details()