#########################################################################
#
# Copyright (C) 2024 OSGeo
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <http://www.gnu.org/licenses/>.
#
#########################################################################

"""
Schema preprocessing hooks for drf-spectacular.
These hooks are used to filter out or modify endpoints before schema generation.
"""


def exclude_metadata_viewset(endpoints):
    """
    Exclude MetadataViewSet from schema generation as it uses incompatible ViewSet
    that doesn't work with drf-spectacular's AutoSchema.

    This is a preprocessing hook for SPECTACULAR_SETTINGS.
    """

    filtered_endpoints = []

    for path, path_regex, method, callback in endpoints:
        # Skip metadata API endpoints that use incompatible ViewSet
        if hasattr(callback, "cls") and callback.cls.__name__ == "MetadataViewSet":
            continue
        filtered_endpoints.append((path, path_regex, method, callback))

    return filtered_endpoints
