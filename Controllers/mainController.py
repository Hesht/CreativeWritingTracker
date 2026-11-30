from controller import DataController 
from views import MainMenu 

class MainMenuController(DataController):
    def __init__(self):
        DataController.__init__(self)
        
    def getView(self, parent, sceneController):
        return MainMenu(parent, sceneController)