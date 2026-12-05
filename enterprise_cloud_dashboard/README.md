# Enterprise Cloud Management Dashboard

A beginner-friendly Flask prototype for the BIT35103 Cloud Computing project.

## Important
The initial records are demonstration/sample data. They are not live AWS measurements.
This first step runs locally on your computer. AWS deployment and live cloud monitoring
will be separate later steps.

## 1. Requirements
- Python 3.10 or newer
- Visual Studio Code (recommended)
- Internet connection for installing Python packages

## 2. Open the project
Extract the ZIP file, then open the `enterprise_cloud_dashboard` folder in VS Code.

## 3. Create a virtual environment (Windows PowerShell)
Open Terminal in VS Code and run:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, run this once in the same terminal:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## 4. Install packages
```powershell
py -m pip install -r requirements.txt
```

## 5. Run the application
```powershell
py app.py
```

Open this address in your browser:
http://127.0.0.1:5000

## 6. Dashboard pages
- `/` Dashboard overview
- `/servers` Server monitoring
- `/alerts` Security alerts (you can mark an alert as reviewed)
- `/backups` Backup records
- `/costs` Estimated cloud expenses
- `/downtime` Downtime incidents\n- `/future-developments` Proposed future enhancements for enterprise cloud managed services

## 7. Future developments page\nThe Future Developments page presents proposed capabilities: AI-powered monitoring, automated IT management, hybrid and multi-cloud management, advanced cloud security, and predictive maintenance. These are roadmap ideas only; they are not implemented or connected to live cloud services in this prototype.\n\n## 8. Next development stages
1. Confirm the local application works.
2. Improve the interface and add features if needed.
3. Configure a MySQL database on Amazon RDS.
4. Deploy the Flask application to AWS Elastic Beanstalk.
5. Replace demonstration data with actual AWS monitoring data where practical.

## Troubleshooting
- If `py` is not recognized, install Python from https://www.python.org/downloads/ and select "Add Python to PATH".
- If port 5000 is already in use, close the other application using it.
- If a package installation fails, check that the virtual environment is activated and try `py -m pip install -r requirements.txt` again.
