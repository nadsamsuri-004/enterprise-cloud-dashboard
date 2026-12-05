import os
from datetime import datetime, date
from decimal import Decimal

from flask import Flask, render_template, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "change-this-secret-key")

# Local development uses SQLite. AWS can use MySQL by setting DATABASE_URL.
database_url = os.getenv("DATABASE_URL", "sqlite:///enterprise_cloud.db")
if database_url.startswith("mysql://"):
    database_url = database_url.replace("mysql://", "mysql+pymysql://", 1)

app.config["SQLALCHEMY_DATABASE_URI"] = database_url
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)


class Server(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(30), nullable=False)
    cpu = db.Column(db.Integer, nullable=False, default=0)
    memory = db.Column(db.Integer, nullable=False, default=0)
    storage = db.Column(db.Integer, nullable=False, default=0)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow)


class Alert(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    alert_type = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(250), nullable=False)
    severity = db.Column(db.String(30), nullable=False)
    status = db.Column(db.String(30), nullable=False, default="New")
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Backup(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    backup_name = db.Column(db.String(100), nullable=False)
    backup_date = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.String(30), nullable=False)
    storage_location = db.Column(db.String(150), nullable=False)


class Expense(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    resource_name = db.Column(db.String(100), nullable=False)
    resource_type = db.Column(db.String(60), nullable=False)
    estimated_cost = db.Column(db.Float, nullable=False)
    recorded_date = db.Column(db.Date, default=date.today)


class Incident(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    server_name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.String(250), nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    incident_date = db.Column(db.DateTime, default=datetime.utcnow)


def seed_database():
    """Insert demonstration records once, when the database is empty."""
    if Server.query.first():
        return

    db.session.add_all([
        Server(name="Application Server 01", status="Running", cpu=45, memory=62, storage=55),
        Server(name="Database Server 01", status="High Usage", cpu=89, memory=81, storage=72),
        Server(name="Backup Server 01", status="Running", cpu=32, memory=40, storage=68),
        Server(name="Web Server 02", status="Offline", cpu=0, memory=0, storage=35),
    ])

    db.session.add_all([
        Alert(alert_type="Unusual login attempt",
              description="Several unsuccessful login attempts were recorded.",
              severity="High", status="New"),
        Alert(alert_type="High CPU usage",
              description="Database Server 01 has reached 89% CPU usage.",
              severity="Medium", status="New"),
        Alert(alert_type="Storage warning",
              description="Backup storage is approaching its configured limit.",
              severity="Low", status="Reviewed"),
    ])

    db.session.add_all([
        Backup(backup_name="Daily Database Backup", status="Completed",
               storage_location="Demo cloud storage location"),
        Backup(backup_name="Application Files Backup", status="Pending",
               storage_location="Demo cloud storage location"),
        Backup(backup_name="Weekly System Backup", status="Failed",
               storage_location="Demo cloud storage location"),
    ])

    db.session.add_all([
        Expense(resource_name="Application Server", resource_type="Compute", estimated_cost=850.00),
        Expense(resource_name="Database Storage", resource_type="Storage", estimated_cost=620.00),
        Expense(resource_name="Network Services", resource_type="Networking", estimated_cost=380.00),
        Expense(resource_name="Backup Storage", resource_type="Storage", estimated_cost=600.00),
    ])

    db.session.add_all([
        Incident(server_name="Web Server 02",
                 description="Demonstration incident: server became unavailable.",
                 duration_minutes=25),
        Incident(server_name="Database Server 01",
                 description="Demonstration incident: temporary performance issue.",
                 duration_minutes=12),
    ])
    db.session.commit()


@app.route("/")
def dashboard():
    servers = Server.query.order_by(Server.id).all()
    alerts = Alert.query.order_by(Alert.created_at.desc()).limit(5).all()
    backups = Backup.query.order_by(Backup.backup_date.desc()).limit(5).all()
    total_cost = db.session.query(db.func.sum(Expense.estimated_cost)).scalar() or 0
    running_count = Server.query.filter_by(status="Running").count()
    open_alerts = Alert.query.filter_by(status="New").count()
    average_cpu = round(sum(s.cpu for s in servers) / len(servers)) if servers else 0

    return render_template(
        "dashboard.html",
        servers=servers,
        alerts=alerts,
        backups=backups,
        total_cost=total_cost,
        running_count=running_count,
        open_alerts=open_alerts,
        average_cpu=average_cpu,
    )


@app.route("/servers")
def servers():
    return render_template("servers.html", servers=Server.query.order_by(Server.id).all())


@app.route("/alerts")
def alerts():
    return render_template("alerts.html", alerts=Alert.query.order_by(Alert.created_at.desc()).all())


@app.route("/alerts/<int:alert_id>/review", methods=["POST"])
def review_alert(alert_id):
    alert = db.get_or_404(Alert, alert_id)
    alert.status = "Reviewed"
    db.session.commit()
    flash("Alert marked as reviewed.", "success")
    return redirect(url_for("alerts"))


@app.route("/backups")
def backups():
    return render_template("backups.html", backups=Backup.query.order_by(Backup.backup_date.desc()).all())


@app.route("/costs")
def costs():
    expenses = Expense.query.order_by(Expense.recorded_date.desc()).all()
    total_cost = sum(item.estimated_cost for item in expenses)
    return render_template("costs.html", expenses=expenses, total_cost=total_cost)


@app.route("/future-developments")
def future_developments():
    """Explain proposed next-stage capabilities; these are not live features yet."""
    return render_template("future_developments.html")


@app.route("/downtime")
def downtime():
    incidents = Incident.query.order_by(Incident.incident_date.desc()).all()
    total_minutes = sum(item.duration_minutes for item in incidents)
    return render_template("downtime.html", incidents=incidents, total_minutes=total_minutes)


with app.app_context():
    db.create_all()
    seed_database()


if __name__ == "__main__":
    app.run(debug=True)
