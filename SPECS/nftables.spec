Name:           nftables
Version:        1.1.6
Release:        1%{?dist}
Summary:        nftables is a tool for configuring firewall rules in the Linux kernel
Summary(ru):    nftables — инструмент настройки правил файервола в ядре Linux
License:        GPL-2.0-only
URL:            https://netfilter.org/projects/nftables
Source0:        https://www.netfilter.org/pub/nftables/nftables-%{version}.tar.xz
Source1:        %{name}.service
Source2:        %{name}.conf
Source3:        nft_ruleset_niceos.nft

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  bison
BuildRequires:  flex
BuildRequires:  gcc
BuildRequires:  gmp-devel
BuildRequires:  iptables-devel
BuildRequires:  jansson-devel
BuildRequires:  libedit-devel
BuildRequires:  libmnl-devel
BuildRequires:  libnftnl-devel
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  python3-devel
BuildRequires:  readline-devel
BuildRequires:  systemd-devel

Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description
nftables is the Linux kernel packet filtering framework user-space tool. It replaces iptables and provides a more
consistent syntax and improved performance for building and managing firewall rules.

%description -l ru
nftables — пользовательская утилита для настройки пакетной фильтрации в ядре Linux. Она предназначена для замены
iptables и предоставляет более единый синтаксис и лучшую производительность для создания и управления правилами
файервола.

%package libs
Summary:        Libraries for nftables
Summary(ru):    Библиотеки для nftables
Requires:       gmp
Requires:       iptables-libs
Requires:       jansson
Requires:       libedit
Requires:       libmnl
Requires:       libnftnl

%description -n %{name}-libs
Runtime library for nftables (libnftables).

%description -l ru -n %{name}-libs
Библиотека времени выполнения для nftables (libnftables).

%package devel
Summary:        Development files for nftables
Summary(ru):    Файлы разработки для nftables
Requires:       %{name}-libs%{?_isa} = %{version}-%{release}

%description -n %{name}-devel
Headers and pkg-config file needed to build software against libnftables.

%description -l ru -n %{name}-devel
Заголовочные файлы и pkg-config, необходимые для сборки программ с libnftables.

%package -n python3-%{name}
Summary:        Python 3 bindings for nftables
Summary(ru):    Python 3-привязки для nftables
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description -n python3-%{name}
Python 3 bindings for libnftables.

%description -l ru -n python3-%{name}
Python 3 привязки к libnftables для управления nftables из Python-приложений.

%prep
%autosetup -n %{name}-%{version}

%build
%configure \
    --disable-silent-rules \
    --with-xtables \
    --with-json \
    --disable-man-doc \
    --enable-python \
    --with-python-bin=%{python3} \
    --disable-static
%make_build

pushd py
%py3_build
popd

%install
%make_install

pushd py
%py3_install
popd

# RU: systemd unit и preset.
# EN: systemd unit and preset.
install -D -m 0644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service
install -D -m 0644 /dev/null %{buildroot}%{_presetdir}/10-%{name}.preset
echo "disable %{name}.service" > %{buildroot}%{_presetdir}/10-%{name}.preset

# RU: Конфиг sysconfig.
# EN: sysconfig configuration.
install -D -m 0600 %{SOURCE2} %{buildroot}%{_sysconfdir}/sysconfig/%{name}.conf

# RU: Дефолтный ruleset.
# EN: Default ruleset.
install -d -m 0700 %{buildroot}%{_sysconfdir}/%{name}
install -D -m 0600 %{SOURCE3} %{buildroot}%{_sysconfdir}/%{name}/nft_ruleset_niceos.nft

%post -n %{name}-libs -p /sbin/ldconfig
%postun -n %{name}-libs -p /sbin/ldconfig

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun_with_restart %{name}.service

%files
%license COPYING
%{_sbindir}/nft
%config(noreplace) %{_sysconfdir}/%{name}/
%config(noreplace) %{_sysconfdir}/sysconfig/%{name}.conf
%{_unitdir}/%{name}.service
%{_presetdir}/10-%{name}.preset
%{_datadir}/doc/%{name}/examples/
%{_datadir}/%{name}/

%files -n %{name}-libs
%{_libdir}/libnftables.so.*

%files -n %{name}-devel
%{_includedir}/%{name}/libnftables.h
%{_libdir}/libnftables.so
%{_libdir}/pkgconfig/libnftables.pc

%files -n python3-%{name}
%{python3_sitelib}/nftables*

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 1.1.6-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
