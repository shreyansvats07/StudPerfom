from setuptools import setup, find_packages

HYPE_E_DOT = '-e .'

def get_requirements(file_path:str) ->list[str]:
    '''
    This function will return the list of requirements from the given file path.
    '''
    requirements = []
    with open(file_path, 'r') as file_obj:
        requirements = file_obj.readlines()
        requirements = [req.replace('\n', '') for req in requirements]

        if HYPE_E_DOT in requirements:
            requirements.remove(HYPE_E_DOT)

    return requirements



setup(
    name='StudPerfom',
    version='0.1',
    author='Shreyans Vats',
    author_email='sh3107.vats@gmail.com',
    description='A machine learning project to predict student performance',
    packages=find_packages(),
    install_requires=get_requirements('requirements.txt'),
)    
    
