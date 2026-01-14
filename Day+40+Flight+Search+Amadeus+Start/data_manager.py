import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
headers = {
    "Authorization": f"Bearer {os.environ.get('SHEETY_TOKEN')}"
}

class DataManager:

    def __init__(self):
        self._user = os.environ["SHEETY_USERNAME"]
        self._password = os.environ["SHEETY_PASSWORD"]
        self._authorization = HTTPBasicAuth(self._user, self._password)
        self.destination_data = {}
        self.sheety_prices=os.environ["SHEETY_PRICES_ENDPOINT"]
        self.sheety_users=os.environ["SHEETY_USER_ENDPOINT"]

    def get_user_emails(self):
        response=requests.get(url=self.sheety_users,headers=headers)
        info=response.json()
        emails=info["users"]
        customer_email_list = [row["enterYourEmailId?"] for row in emails]
        return(customer_email_list)

    def get_destination_data(self):
        # Use the Sheety API to GET all the data in that sheet and print it out.
        response = requests.get(url= self.sheety_prices,headers=headers)
        data = response.json()
        self.destination_data = data["prices"]
        # Try importing pretty print and printing the data out again using pprint() to see it formatted.
        # pprint(data)
        return self.destination_data

    # In the DataManager Class make a PUT request and use the row id from sheet_data
    # to update the Google Sheet with the IATA codes. (Do this using code).
    def update_destination_codes(self):
        for city in self.destination_data:
            new_data = {
                "price": {
                    "iataCode": city["iataCode"]
                }
            }
            response = requests.put(
                url=f"{self.sheety_prices}/{city['id']}",
                json=new_data,
                headers=headers
            )
            return response.text
