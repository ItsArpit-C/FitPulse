from unittest.mock import patch

import requests
from django.contrib.auth.models import User
from django.test import RequestFactory, TestCase, override_settings

from .views import usda_search


class USDASearchTests(TestCase):
    @override_settings(USDA_API_KEY='test-key')
    @patch('nutrition.views.requests.get')
    def test_upstream_http_error_status_is_logged(self, mock_get):
        upstream_response = requests.Response()
        upstream_response.status_code = 401
        mock_get.return_value.raise_for_status.side_effect = requests.HTTPError(
            response=upstream_response
        )
        request = RequestFactory().get(
            '/nutrition/usda-search/',
            {'q': 'paneer'}
        )
        request.user = User.objects.create_user('tester', password='pass12345')

        with self.assertLogs('nutrition.views', level='WARNING') as captured:
            response = usda_search(request)

        self.assertEqual(response.status_code, 503)
        self.assertIn('HTTPError', captured.output[0])
        self.assertIn('upstream_status=401', captured.output[0])


class USDASearchAccessTests(TestCase):
    def test_anonymous_users_are_redirected_to_login(self):
        """The endpoint spends our USDA API quota, so it must not be public."""
        response = self.client.get('/nutrition/usda-search/', {'q': 'paneer'})
        self.assertEqual(response.status_code, 302)
        self.assertIn('/login/', response['Location'])
