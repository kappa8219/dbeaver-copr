%global debug_package %{nil}
%global __strip /bin/true
%global __requires_exclude_from ^%{_datadir}/dbeaver-ce/.*$

Name:           dbeaver-ce
Version:        26.3.1
Release:        1%{?dist}
Summary:        Universal Database Manager and SQL Client
License:        Apache-2.0
URL:            https://dbeaver.io/
Source0:        https://github.com/dbeaver/dbeaver/releases/download/%{version}/dbeaver-ce-%{version}-linux-x86_64.rpm
Source1:        https://github.com/dbeaver/dbeaver/releases/download/%{version}/dbeaver-ce-%{version}-linux-aarch64.rpm
ExclusiveArch:  x86_64 aarch64

BuildRequires:  cpio
BuildRequires:  desktop-file-utils
BuildRequires:  rpm

%description
DBeaver Community Edition is a free and open source universal database manager
and SQL client.

%prep
%ifarch x86_64
%global upstream_rpm %{SOURCE0}
%global upstream_sha256 d364f080218a4b53b5224f7dcb0da8d48f61903e9dc831998ad453d117cacfd8
%else
%global upstream_rpm %{SOURCE1}
%global upstream_sha256 5b1b4f579ca991e8e2a3dbadf4421db32d67255d10b236424f5d788d1136ec89
%endif
echo "%{upstream_sha256}  %{upstream_rpm}" | sha256sum --check

%install
rpm2cpio %{upstream_rpm} | cpio --extract --make-directories --quiet --directory %{buildroot}
ln -snf ../share/dbeaver-ce/dbeaver %{buildroot}%{_bindir}/dbeaver-ce
find %{buildroot}%{_datadir}/dbeaver-ce -mindepth 1 -maxdepth 1 ! -name licenses \
    -printf '%{_datadir}/dbeaver-ce/%%f\n' > %{name}.files

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/dbeaver-ce.desktop

%files -f %{name}.files
%license %{_datadir}/dbeaver-ce/licenses
%{_bindir}/dbeaver-ce
%{_datadir}/applications/dbeaver-ce.desktop

%changelog
* Mon Dec 21 2026 OK <4374115+kappa8219@users.noreply.github.com> - 26.3.1-1
- Update to DBeaver CE 26.3.1

* Tue Dec 01 2026 OK <4374115+kappa8219@users.noreply.github.com> - 26.3.0-1
- Update to DBeaver CE 26.3.0

* Wed Nov 25 2026 OK <4374115+kappa8219@users.noreply.github.com> - 26.2.5.2-1
- Update to DBeaver CE 26.2.5.2

* Mon Nov 16 2026 OK <4374115+kappa8219@users.noreply.github.com> - 26.2.5-1
- Update to DBeaver CE 26.2.5

* Tue Oct 27 2026 OK <4374115+kappa8219@users.noreply.github.com> - 26.2.4-1
- Update to DBeaver CE 26.2.4

* Mon Oct 19 2026 OK <4374115+kappa8219@users.noreply.github.com> - 26.2.3-1
- Update to DBeaver Community Edition 26.2.3
