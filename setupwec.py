import os

chromium_version = '141.0.7390.122'

def setup_envirnoment():
    os.system('sudo npm install -g n')
    os.system('sudo n latest')
    os.system('sudo npm install puppeteer@latest')

    os.system('sudo npm config set @EDPS:registry https://code.europa.eu/api/v4/projects/812/packages/npm/')
    os.system('sudo npm install --global @EDPS/website-evidence-collector')

    os.system(f'npx puppeteer browsers install chrome@{chromium_version}')

if __name__ in "__main__": 
    setup_envirnoment()
