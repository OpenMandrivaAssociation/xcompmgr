Name:		xcompmgr
Version:	1.1.10
Release:	2
Summary:	Sample X Compositing Manager
Source0:	https://xorg.freedesktop.org/releases/individual/app/%{name}-%{version}.tar.xz
URL:		https://cgit.freedesktop.org/xorg/app/xcompmgr/
License:	MIT
Group:		System/X11
BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	libtool-base
BuildRequires:	slibtool
BuildRequires:	make
BuildRequires:	pkgconfig(xcomposite)
BuildRequires:	pkgconfig(xfixes)
BuildRequires:	pkgconfig(xdamage)
BuildRequires:	pkgconfig(xrender)
BuildRequires:	pkgconfig(xext)
BuildRequires:	pkgconfig(xorg-macros)

%description
Sample X Compositing Manager.

%prep
%autosetup -p1

%build
%configure
%make_build

%install
%make_install

%files
%doc ChangeLog
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1*
