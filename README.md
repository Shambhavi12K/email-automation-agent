##Features

Automates Outlook login

Composes a new email

Fills recipient, subject, and message

Sends the email automatically

Fully command-line driven

Works on any Windows system with Chrome installed


##Project Files
email-automation-agent/
│
├── send_email_agent.py      
├── requirements.txt         
└── README.md               

##Installation
1. Create and activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

2. Install dependencies
pip install -r requirements.txt


(If you don’t have the file yet)

pip install selenium webdriver-manager
pip freeze > requirements.txt

##How to Run

Use the following command:

python send_email_agent.py --email YOUR_OUTLOOK_EMAIL --password YOUR_PASSWORD --to RECEIVER_EMAIL --subject "Your Subject" --message "Your Message"

