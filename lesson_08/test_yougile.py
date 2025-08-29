import requests

base_url = 'https://ru.yougile.com'


def test_created_project_pozitiv():
    user = {
        'login': '',
        'password': '',
        'companyId': ''
        }

    project = {
        'title': 'SuperProject',
        'users': {}
    }
    resp = requests.post(base_url+'/api-v2/auth/keys', json=user)
    api_key = resp.json()["key"]

    my_heders = {"Authorization": f"Bearer {api_key}"}
    resp = requests.post(base_url+'/api-v2/projects',
                         json=project, headers=my_heders)
    assert resp.status_code == 201


def test_created_project_negative():
    user = {
        'login': '',
        'password': '',
        'companyId': ''
        }

    project = {
        'title': '',
        'users': {}
    }
    resp = requests.post(base_url+'/api-v2/auth/keys', json=user)
    api_key = resp.json()["key"]

    my_heders = {"Authorization": f"Bearer {api_key}"}
    resp = requests.post(base_url+'/api-v2/projects',
                         json=project, headers=my_heders)
    assert resp.status_code == 400


def test_change_project_pozitiv():
    user = {
        'login': '',
        'password': '',
        'companyId': ''
        }

    project = {
        'title': 'SuperProject',
        'users': {}
        }

    update_project = {
        'title': 'UpdateSuperProject',
        'users': {}
        }

    resp = requests.post(base_url+'/api-v2/auth/keys', json=user)
    api_key = resp.json()["key"]

    my_heders = {"Authorization": f"Bearer {api_key}"}
    resp = requests.post(base_url+'/api-v2/projects',
                         json=project, headers=my_heders)
    id_project = resp.json()["id"]

    resp = requests.put(base_url+'/api-v2/projects/'+id_project,
                        json=update_project,  headers=my_heders)
    assert resp.status_code == 200


def test_change_project_negative():
    user = {
        'login': '',
        'password': '',
        'companyId': ''
        }

    project = {
        'title': 'SuperProject',
        'users': {}
        }

    update_project = {
        'title': 'UpdateSuperProject',
        'users': {}
        }

    resp = requests.post(base_url+'/api-v2/auth/keys', json=user)
    api_key = resp.json()["key"]

    my_heders = {"Authorization": f"Bearer {api_key}"}
    resp = requests.post(base_url+'/api-v2/projects',
                         json=project, headers=my_heders)
    id_project = "non_existent_project_id"

    resp = requests.put(base_url+'/api-v2/projects/'+id_project,
                        json=update_project,  headers=my_heders)
    assert resp.status_code == 404


def test_get_project_pozitiv():
    user = {
        'login': '',
        'password': '',
        'companyId': ''
        }

    project = {
        'title': 'SuperProject',
        'users': {}
    }
    resp = requests.post(base_url+'/api-v2/auth/keys', json=user)
    api_key = resp.json()["key"]

    my_heders = {"Authorization": f"Bearer {api_key}"}
    resp = requests.post(base_url+'/api-v2/projects',
                         json=project, headers=my_heders)
    assert resp.status_code == 201
    id_project = resp.json()["id"]

    resp = requests.get(base_url+'/api-v2/projects/'+id_project,
                        json=project, headers=my_heders)
    assert resp.status_code == 200


def test_get_project_negative():
    user = {
        'login': '',
        'password': '',
        'companyId': ''
        }

    project = {
        'title': 'SuperProject',
        'users': {}
    }
    resp = requests.post(base_url+'/api-v2/auth/keys', json=user)
    api_key = resp.json()["key"]

    my_heders = {"Authorization": f"Bearer {api_key}"}
    resp = requests.post(base_url+'/api-v2/projects',
                         json=project, headers=my_heders)
    assert resp.status_code == 201
    id_project = "non_existent_project_id"

    resp = requests.get(base_url+'/api-v2/projects/'+id_project,
                        json=project, headers=my_heders)
    assert resp.status_code == 404
