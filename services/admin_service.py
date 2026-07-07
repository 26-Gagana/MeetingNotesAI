from models.user import User
from models.report import Report
from models.download import Download
from extensions import db
from sqlalchemy import func
from datetime import date


class AdminService:

    @staticmethod
    def get_dashboard_data():

        total_users = User.query.filter_by(role="user").count()

        total_admins = User.query.filter_by(role="admin").count()

        total_reports = Report.query.count()

        total_downloads = Download.query.count()

        users = User.query.order_by(User.id.desc()).all()

        reports = Report.query.order_by(
            Report.generated_at.desc()
        ).limit(10).all()

        today = date.today()

        reports_today = Report.query.filter(
            func.date(Report.generated_at) == today
        ).count()

        downloads_today = Download.query.filter(
            func.date(Download.downloaded_at) == today
        ).count()

        return {

            "total_users": total_users,

            "total_admins": total_admins,

            "total_reports": total_reports,

            "total_downloads": total_downloads,

            "reports_today": reports_today,

            "downloads_today": downloads_today,

            "users": users,

            "reports": reports

        }