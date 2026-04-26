import datetime

class Task:
    def __init__(self, task, addDate=None, expireDate=None, description=None, status=False):
        self.task = task
        if addDate == None:
            self.addDate = datetime.now()
        else:
            self.addDate = addDate
        self.expireDate = expireDate
        self.description = description
        self.status = status
        
    def __str__(self):
        add_date = 'None' if self.addDate is None else self.addDate.strftime("%Y/%m/%d")
        exp_date = 'None' if self.expireDate is None else self.expireDate.strftime("%Y/%m/%d")  # date format YYYY/MM/DD
        desc = self.description if self.description else "empty"
        status = 'done' if self.status else 'undone'
        return f"Task: {self.task}; Add date: {add_date}; Expire date: {exp_date}; Description: {desc}, Status: {status}"
    
    def to_dict(self):
        oneTask = {
            "task" : self.task,
            "addDate" : self.addDate.isoformat() if self.addDate else None,
            "expireDate" : self.expireDate.isoformat() if self.expireDate else None,
            "description" : self.description,
            "status" : self.status
        }
        return oneTask