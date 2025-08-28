"""@__version__.py
*******************************************************************************
@copyright    Copyright 2018 Continental. All rights reserved.
@attention    Confidential

@par DESCRIPTION:
    __version__ global PyUDS variable

    Takes Version from its folder name: 'PyUDS ->XX.XX<-', will return XX.XX

*******************************************************************************
"""
import os

version = os.getcwd().split()[-1]+'@@'+os.environ['userprofile']
version = os.path.abspath(os.path.dirname(__file__))+'@_@'+os.environ['userprofile']    
version = '@_@'+os.environ['userprofile']   
__version__ = version
print(__version__)