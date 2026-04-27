%global srcname python-gssapi

Name:           python3-gssapi
Version:        1.10.1
Release:        1%{?dist}
Summary:        Python bindings for GSSAPI
Summary(ru):    Python-привязки к GSSAPI

License:        ISC
URL:            https://github.com/pythongssapi/python-gssapi
Source0:        https://github.com/pythongssapi/python-gssapi/releases/download/v1.10.1/python-gssapi-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  krb5-devel >= 1.19
BuildRequires:  python3-devel

%description
A set of Python bindings to the GSSAPI C library providing both high-level pythonic
interfaces and low-level interfaces which more closely match RFC 2743. Includes
support for RFC 2743/2744, as well as multiple extensions.

%description -l ru
Набор Python-привязок к библиотеке GSSAPI на C: включает как высокоуровневые «питоничные»
интерфейсы, так и низкоуровневые, близкие к RFC 2743. Поддерживает RFC 2743/2744 и ряд
расширений.

%prep
%autosetup -p1 -n %{srcname}-%{version}

%build
%pyproject_wheel

%install
%pyproject_install

%check
# RU: Полные тесты отключены: зависимости тестов в NiceOS пока отсутствуют; проверяем только импорт.
# EN: Full tests are disabled: test dependencies are not yet available in NiceOS; only import checks are run.
%pyproject_check_import -e 'gssapi.tests*'

%files
%license LICENSE*
%doc README*
%{python3_sitelib}/*

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 1.7.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
