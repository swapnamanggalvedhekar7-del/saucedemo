from pages.loginpage import Loginpage
from utils import jsonreader
import pytest

login_data = []
validjsondata = jsonreader.read_json("valid_credentials.json")
for data in validjsondata:
    login_data.append((data["Email_Address"],data["Password"]))

login_invaliddata = []
invalidjsondata = jsonreader.read_json("invalid_credentiuals.json")
for data in invalidjsondata:
    login_invaliddata.append((data["Email_Address"],data["Password"]))


@pytest.mark.parametrize("email_address,password",login_data)
def test_login_with_valid_crdentials(page, email_address,password):
    loginpage = Loginpage(page)
    loginpage.launch_url()
    loginpage.enter_username(email_address)
    loginpage.enter_password(password)
    loginpage.validate_login()

@pytest.mark.parametrize("email_address,password",login_invaliddata)
def test_login_with_invalid_crdentials(page, email_address,password):
    loginpage = Loginpage(page)
    loginpage.launch_url()
    loginpage.enter_username(email_address)
    loginpage.enter_password(password)
    loginpage.validate_login()
    loginpage.check_error_message()



