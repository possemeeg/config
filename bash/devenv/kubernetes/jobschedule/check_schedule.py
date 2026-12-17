from time import time
from logging import getLogger
import os.path
from googleapiclient.discovery import build
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from functools import partial
from datetime import datetime, timedelta
from collections import namedtuple

# If modifying these scopes, delete the file token.json.
SCOPES = ['https://www.googleapis.com/auth/spreadsheets']

# The ID and range of a sample spreadsheet.
SAMPLE_SPREADSHEET_ID = '1ziNJGZfSYE58WHJzBYkTaUZ-CGVsBU2YYh3YfyIX3wY'
SAMPLE_RANGE_NAME = 'Sheet1!A1:C2'

logger = getLogger()

RunRow = namedtuple('RunRow', 'index values')

try:
    from kubernetes import client, config
except:
    logger.warning('Not supporting kubernetes function')

def main():
    today = datetime.today().date()
    service = create_service()

    for row in get_rows(service):
        col_date = partial(cell_date, row.values)

        date_of_run = col_date(0)
        if len(row.values) > 2:
            print('already run for date', date_of_run)
            continue

        date_of_gather = date_of_run - timedelta(days=1)
        if date_of_gather <= today:
            print('running', row, date_of_run)
            write_cell(service, row.index, date_of_gather=today.strftime('%d/%m/%Y'))

def cell_date(row, col):
    return datetime.strptime(row[0], '%d/%m/%Y').date()

def get_rows(service):
    get = partial(service.spreadsheets().values().get, spreadsheetId=SAMPLE_SPREADSHEET_ID)
    result = get(range=f'Sheet1!A2:C200').execute()
    return [RunRow(2+n, row) for n, row in enumerate(result.get('values', []))]

def write_cell(service, index, *, date_of_gather = None, date_of_send = None):
    if date_of_gather:
        value = date_of_gather
        cell = 'B'
    else:
        value = date_of_send
        cell = 'C'
    range_name = f'Sheet1!{cell}{index}:{cell}{index}'
    body = {
            'values': [
                [
                    value
                    ]
                ]}

    service.spreadsheets().values().update(
        spreadsheetId=SAMPLE_SPREADSHEET_ID, range=range_name,
        valueInputOption='USER_ENTERED', body=body).execute()

def create_service():
    creds = None
    # The file token.json stores the user's access and refresh tokens, and is
    # created automatically when the authorization flow completes for the first
    # time.
    if os.path.exists('token.json'):
        creds = Credentials.from_authorized_user_file('token.json', SCOPES)
    # If there are no (valid) credentials available, let the user log in.
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                'credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        # Save the credentials for the next run
        with open('token.json', 'w') as token:
            token.write(creds.to_json())

    return build('sheets', 'v4', credentials=creds)

def start_job():
    namespace = 'default'
    cronjob_name = 'test-job'
    job_name = f'test-job-{int(time())}'

    logger.info('Starting job %s from cronjob %s in namespace %s',
            job_name, cronjob_name, namespace)

    config.load_incluster_config()

    batch_v1 = client.BatchV1Api()
    batch_v1beta1 = client.BatchV1beta1Api()
    
    cron_job = batch_v1beta1.read_namespaced_cron_job(cronjob_name, namespace)
    
    job = client.V1Job(
        api_version='batch/v1',
        kind='Job',
        metadata=client.models.V1ObjectMeta(
            name=job_name,
            # This annotation is added by kubectl, probably best to add it ourselves as well
            annotations={"cronjob.kubernetes.io/instantiate": "manual"}
        ),
        spec=cron_job.spec.job_template.spec
    )
    
    result = batch_v1.create_namespaced_job(namespace, job)

    logger.info('Job %s started', job_name)

if __name__ == '__main__':
    main()
