from django.contrib.auth import get_user_model
from django.test import TestCase
from rest_framework.test import APIClient
from .models import Menu
class RestaurantTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = get_user_model().objects.create_user(username='tester', password='ExamplePass123!')
    def test_home(self):
        self.assertEqual(self.client.get('/').status_code, 200)
    def test_menu(self):
        Menu.objects.create(title='Salad', price='10.00', inventory=5)
        self.assertEqual(self.client.get('/restaurant/menu/').data[0]['title'], 'Salad')
    def test_booking_auth(self):
        self.assertEqual(self.client.get('/restaurant/booking/tables/').status_code, 401)
    def test_booking_crud(self):
        self.client.force_authenticate(user=self.user)
        url = '/restaurant/booking/tables/'
        data = {'name':'Jane','no_of_guests':2,'booking_date':'2027-01-01T19:00:00Z'}
        response = self.client.post(url,data,format='json')
        self.assertEqual(response.status_code,201)
        detail = url + str(response.data['id']) + '/'
        self.assertEqual(self.client.get(detail).status_code,200)
        data['no_of_guests']=3
        self.assertEqual(self.client.put(detail,data,format='json').status_code,200)
        self.assertEqual(self.client.delete(detail).status_code,204)
    def test_token(self):
        self.assertEqual(self.client.post('/auth/token/login/',{'username':'tester','password':'ExamplePass123!'}).status_code,200)
