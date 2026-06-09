
from cc3d import CompuCellSetup
        

from celulita_pruebaSteppables import celulita_pruebaSteppable

CompuCellSetup.register_steppable(steppable=celulita_pruebaSteppable(frequency=1))


CompuCellSetup.run()
