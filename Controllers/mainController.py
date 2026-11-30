import sys
sys.path.insert(0, "../Models")

from controller import DataController 
from views import mainMenu 

class MainMenuController(DataController):
    def __init__(self):
        DataController.__init__(self)
        
    def getView(parent, sceneController):
        return mainMenu(parent, sceneController)