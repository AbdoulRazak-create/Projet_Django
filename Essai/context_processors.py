from datetime import datetime
def get_info(request):
    date_actuelle=datetime.now()
    return {'date_actuelle':date_actuelle}
