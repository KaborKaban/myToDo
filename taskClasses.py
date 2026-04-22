import datetime

class Task:
    def __init__(self, task, expireDate=None, description=None, status=False):
        self.task = task
        self.addDate = datetime.datetime.now()
        self.expireDate = expireDate
        self.description = description
        self.status = status
        
    def __str__(self):
        add_date = self.addDate.strftime("%Y/%m/%d")
        exp_date = 'None' if self.expireDate is None else self.expireDate # date format YYYY/MM/DD
        desc = self.description if self.description else "empty"
        status = 'done' if self.status else 'undone'
        return f"Task: {self.task}; Add date: {add_date}; Expire date: {exp_date}; Description: {desc}, Status: {status}"