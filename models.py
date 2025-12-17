from pydantic import BaseModel
class Expense(BaseModel):
    id : int
    title : str
    description : str
    amount : float
    status : str = "Pending"
    
    
    