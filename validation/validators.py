import re
from typing import Tuple, List, Dict, Any

class ValidationService:

    @staticmethod
    def validate_email(email: str) -> bool:
        if not email:
            return False
        return bool(re.match(r'^[\w\.-]+@[\w\.-]+\.\w{2,}$', email))

    @staticmethod
    def validate_password(password: str) -> Tuple[bool, str]:
        if not password:
            return False, "Password is required"
        if not (8 <= len(password) <= 128):
            return False, "Password length must be 8-128 characters"
        checks = [
            (r'[A-Z]', "one uppercase"),
            (r'[a-z]', "one lowercase"),
            (r'\d', "one digit"),
            (r'[!@#$%^&*(),.?\":{}|<>]', "one special character")
        ]
        for pat, msg in checks:
            if not re.search(pat, password):
                return False, f"Password must contain at least {msg}"
        return True, "Password is valid"

    @staticmethod
    def validate_username(username: str) -> Tuple[bool, str]:
        if not username:
            return False, "Username is required"
        if not (3 <= len(username) <= 20):
            return False, "Username length must be 3-20"
        if not re.match(r'^[a-zA-Z][\w]+$', username):
            return False, "Username must start with a letter, letters/numbers/_ only"
        return True, "Username is valid"

    @staticmethod
    def validate_registration_form(username, email, password, confirm_password, terms_accepted) -> List[str]:
        errors = []
        validators = [
            (ValidationService.validate_username, username),
            (lambda e: (ValidationService.validate_email(e), "Please enter a valid email address")[::2] if not ValidationService.validate_email(e) else (True, ""), email),
            (ValidationService.validate_password, password)
        ]
        for func, arg in validators:
            is_valid, msg = func(arg)
            if not is_valid:
                errors.append(msg)
        if not confirm_password or password != confirm_password:
            errors.append("Passwords do not match or confirmation missing")
        if not terms_accepted:
            errors.append("Accept the Terms and Conditions")
        return errors

    @staticmethod
    def validate_login_form(email: str, password: str) -> List[str]:
        errors = []
        if not email or not email.strip():
            errors.append("Email is required")
        elif not ValidationService.validate_email(email):
            errors.append("Please enter a valid email address")
        if not password or not password.strip():
            errors.append("Password is required")
        return errors

    @staticmethod
    def validate_laptop_specs(specs: Dict[str, Any]) -> Tuple[bool, List[str]]:
        errors = []
        required = {'company', 'type', 'ram', 'weight', 'touchscreen', 'ips', 'screen_size', 'resolution', 'cpu', 'hdd', 'ssd', 'gpu', 'os'}
        for f in required:
            if not specs.get(f):
                errors.append(f"{f.replace('_',' ').title()} is required and non-empty")
        if errors:
            return False, errors
        try:
            if not (1 <= specs['ram'] <= 128):
                errors.append("RAM: 1-128 GB")
            weight = float(specs['weight'])
            if not (0.1 < weight <= 10):
                errors.append("Weight: 0.1-10 kg")
            size = float(specs['screen_size'])
            if not (10 <= size <= 20):
                errors.append("Screen size: 10-20 inches")
            for k in ('hdd', 'ssd'):
                if specs[k] < 0:
                    errors.append(f"{k.upper()} must be >= 0")
            if not ValidationService._validate_resolution(specs['resolution']):
                errors.append("Resolution format invalid (eg. 1920x1080)")
            for d in ('touchscreen', 'ips'):
                if specs[d] not in ('Yes', 'No'):
                    errors.append(f"{d.title()} must be Yes/No")
        except Exception as e:
            errors.append(f"Invalid value: {e}")
        return len(errors) == 0, errors

    @staticmethod
    def _validate_resolution(res: str) -> bool:
        if not res or 'x' not in res:
            return False
        try:
            w, h = map(int, res.split('x'))
            return 800 <= w <= 8000 and 600 <= h <= 6000
        except: return False

    @staticmethod
    def sanitize_input(input_string: str) -> str:
        s = str(input_string)
        s = re.sub(r'[<>"\';{}()]', '', s)
        return s.strip()[:200]

    @staticmethod
    def validate_prediction_input_ranges(specs: Dict[str, Any]) -> List[str]:
        warns = []
        try:
            if specs['ram'] > 64: warns.append("Very high RAM detected")
            elif specs['ram'] < 4: warns.append("Low RAM may affect performance")
            store = specs['hdd'] + specs['ssd']
            if store == 0: warns.append("No storage configured")
            elif store > 4000: warns.append("Very high storage detected")
            weight = float(specs['weight'])
            if weight > 4: warns.append("Very heavy laptop")
            elif weight < 0.8: warns.append("Unusually light laptop")
            size = float(specs['screen_size'])
            if size > 17: warns.append("Large screen; may affect portability")
            elif size < 11: warns.append("Small screen; may affect usability")
        except: pass
        return warns

validator = ValidationService()