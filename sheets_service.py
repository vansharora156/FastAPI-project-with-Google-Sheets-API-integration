import os
from google.oauth2 import service_account
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError

class SheetsService:
    def __init__(self, credentials_path: str):
        self.scopes = ['https://www.googleapis.com/auth/spreadsheets']
        self.credentials_path = credentials_path
        self.creds = None
        
        if os.path.exists(self.credentials_path):
            self.creds = service_account.Credentials.from_service_account_file(
                self.credentials_path, scopes=self.scopes
            )
        else:
            raise FileNotFoundError(f"Credentials file not found at {self.credentials_path}")
            
        self.service = build('sheets', 'v4', credentials=self.creds)

    def read_range(self, spreadsheet_id: str, range_name: str):
        try:
            sheet = self.service.spreadsheets()
            result = sheet.values().get(
                spreadsheetId=spreadsheet_id, range=range_name
            ).execute()
            values = result.get('values', [])
            return values
        except HttpError as err:
            print(f"An error occurred: {err}")
            return None

    def append_row(self, spreadsheet_id: str, range_name: str, values: list):
        try:
            body = {
                'values': [values]
            }
            result = self.service.spreadsheets().values().append(
                spreadsheetId=spreadsheet_id,
                range=range_name,
                valueInputOption='RAW',
                body=body
            ).execute()
            return result
        except HttpError as err:
            print(f"An error occurred: {err}")
            return None

    def update_range(self, spreadsheet_id: str, range_name: str, values: list):
        try:
            body = {
                'values': values
            }
            result = self.service.spreadsheets().values().update(
                spreadsheetId=spreadsheet_id,
                range=range_name,
                valueInputOption='RAW',
                body=body
            ).execute()
            return result
        except HttpError as err:
            print(f"An error occurred: {err}")
            return None

    def clear_range(self, spreadsheet_id: str, range_name: str):
        try:
            result = self.service.spreadsheets().values().clear(
                spreadsheetId=spreadsheet_id,
                range=range_name,
                body={}
            ).execute()
            return result
        except HttpError as err:
            print(f"An error occurred: {err}")
            return None

    def get_spreadsheet_metadata(self, spreadsheet_id: str):
        try:
            result = self.service.spreadsheets().get(
                spreadsheetId=spreadsheet_id
            ).execute()
            return result
        except HttpError as err:
            print(f"An error occurred: {err}")
            return None
