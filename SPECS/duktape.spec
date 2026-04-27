Name:           duktape
Version:        2.7.0
Release:        1%{?dist}

Summary:        An embeddable E5/E5.1 ECMAScript engine with a focus on portability and compact footprint
Summary(ru):    Реализация ECMAScript E5/E5.1 для встраивания и анализа с упором на портативность и компактность
License:        MIT
URL:            http://duktape.org

Source0:        http://duktape.org/%{name}-%{version}.tar.xz
Source1:        duktape.pc.in

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make

%description
Duktape is a lightweight ECMAScript/JavaScript engine designed for embedding into applications. It supports
ECMAScript ES5/ES5.1 with selected additions from ES2015/ES2016, and is optimized for low memory usage and
a compact footprint, making it suitable for embedded and resource-constrained systems.

%description -l ru
Duktape — это легковесный движок ECMAScript/JavaScript, предназначенный для встраивания в приложения. Он
поддерживает стандарт ECMAScript ES5/ES5.1 с некоторыми дополнениями из ES2015/ES2016 и оптимизирован для
минимального потребления памяти и компактного размера, что делает его удобным для встраиваемых и
ресурсоограниченных систем.

%package        devel
Summary:        Development files for Duktape library
Summary(ru):    Файлы для разработки с использованием библиотеки Duktape
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
Development headers, symlinks and pkg-config files for building applications that use the Duktape library.

%description -l ru -n %{name}-devel
Заголовочные файлы, ссылки и файлы pkg-config, необходимые для компиляции приложений, использующих библиотеку Duktape.

%prep
%autosetup -p1

sed -e 's|@prefix@|%{_prefix}|' \
    -e 's|@libdir@|%{_libdir}|' \
    -e 's|@PACKAGE_VERSION@|%{version}|' \
    < %{SOURCE1} > %{name}.pc.in

mv Makefile.sharedlibrary Makefile

%build
%make_build

%install
export INSTALL_PREFIX=%{_prefix}
%make_install

install -Dm0644 %{name}.pc.in %{buildroot}%{_libdir}/pkgconfig/%{name}.pc

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(-,root,root)
%license LICENSE.txt
%doc AUTHORS.rst
%attr(0755,root,root) %{_libdir}/libduktape.so.*
%attr(0755,root,root) %{_libdir}/libduktaped.so.*

%files devel
%defattr(-,root,root)
%doc examples/ README.rst
%{_libdir}/libduktaped.so
%{_libdir}/libduktape.so
%{_includedir}/duk_config.h
%{_includedir}/duktape.h
%{_libdir}/pkgconfig/duktape.pc

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 2.7.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
