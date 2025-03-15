####
#Script permettant de lancer le programme 
####
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))


from interface.app import app
from interface.welcome import write_welcome

if __name__ == "__main__" :
  write_welcome()
  app()
  
