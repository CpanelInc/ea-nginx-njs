Name:           ea-nginx-njs
Version:        1.0.3
# Doing release_prefix this way for Release allows for OBS-proof versioning, See EA-4552 for more details
%define release_prefix 1
Release:        %{release_prefix}%{?dist}.cpanel
Summary:        njs scripting language for ea-nginx
License:        2-clause BSD-like license
Group:          System Environment/Libraries
URL:            http://www.cpanel.net
Vendor:         cPanel, Inc.
BuildRoot:      %{_tmppath}/%{name}-%{version}-%{release}-buildroot

BuildRequires:  ea-nginx-ngxdev
BuildRequires:  libxml2
BuildRequires:  libxml2-devel
BuildRequires:  libxslt-devel
Requires:       ea-nginx

Source0:        %{version}.tar.gz
Source1:        ngx_njs_module.conf

%description
njs is a subset of the JavaScript language that allows extending nginx
functionality. njs is created in compliance with ECMAScript 5.1 (strict mode)
with some ECMAScript 6 and later extensions. The compliance is still evolving.
More information on how to use it can be found at https://nginx.org/en/docs/njs/
This package covers the 'Download and install' portions of that document as
well as loading the modules. All you need to do is add the njs directives
into your custom configurations.

%prep
%setup -q -n njs-%{version}

%build

# You will be in ./nginx-build after this source()
#    so that configure and make etc can happen.
# We probably want to popd back when we are done in there
. /opt/cpanel/ea-nginx-ngxdev/set_NGINX_CONFIGURE_array.sh
./auto/configure "${NGINX_CONFIGURE[@]}" --add-dynamic-module=../nginx/
make %{?_smp_mflags}
popd

%install
mkdir -p %{buildroot}/etc/nginx/conf.d/modules
install %{SOURCE1} %{buildroot}/etc/nginx/conf.d/modules/ngx_njs_module.conf

mkdir -p %{buildroot}%{_libdir}/nginx/modules
install ./nginx-build/objs/ngx_stream_js_module.so %{buildroot}%{_libdir}/nginx/modules/ngx_stream_js_module.so
install ./nginx-build/objs/ngx_http_js_module.so %{buildroot}%{_libdir}/nginx/modules/ngx_http_js_module.so

%clean
rm -rf %{buildroot}

%files
%defattr(0644,root,root,0755)
/etc/nginx/conf.d/modules/ngx_njs_module.conf
%attr(0755,root,root) %{_libdir}/nginx/modules/ngx_http_js_module.so
%attr(0755,root,root) %{_libdir}/nginx/modules/ngx_stream_js_module.so

%changelog
* Fri Dec 11 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 1.0.3-1
- EA-13701: Update ea-nginx-njs from v1.0.2 to v1.0.3

* Thu Dec 10 2026 Cory McIntire <cory.mcintire@webpros.com> - 1.0.2-5
- EA-13699: Build against ea-nginx version v1.31.11

* Tue Nov 24 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 1.0.2-4
- EA-13676: Build against ea-nginx version v1.31.10

* Wed Nov 18 2026 Cory McIntire <cory.mcintire@webpros.com> - 1.0.2-3
- EA-13664: Build against ea-nginx version v1.31.9

* Thu Oct 22 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 1.0.2-2
- EA-13617: Build against ea-nginx version v1.31.8

* Thu Oct 15 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 1.0.2-1
- EA-13599: Update ea-nginx-njs from v1.0.1 to v1.0.2 (CVE-2026-101019, CVE-2026-101025)

* Tue Sep 15 2026 Dan Muey <daniel.muey@webpros.com> - 1.0.1-2
- EA-13555: Build against ea-nginx version v1.31.6

* Thu Sep 03 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 1.0.1-1
- EA-13545: Update ea-nginx-njs from v1.0.0 to v1.0.1

* Tue Aug 25 2026 Cory McIntire <cory.mcintire@webpros.com> - 1.0.0-7
- EA4-317: Drop the PCRE build-dep now that ea-nginx uses PCRE2 on Debian

* Tue Aug 25 2026 Cory McIntire <cory.mcintire@webpros.com> - 1.0.0-6
- EA4-317: Prefer PCRE1 headers in the Debian build root so the module matches ea-nginx

* Tue Aug 25 2026 Cory McIntire <cory.mcintire@webpros.com> - 1.0.0-4
- EA4-317: Build against the same PCRE library as ea-nginx so the module loads on Ubuntu

* Tue Aug 25 2026 Cory McIntire <cory.mcintire@webpros.com> - 1.0.0-3
- EA-13535: Build against ea-nginx version v1.31.4

* Thu Jul 16 2026 Cory McIntire <cory.mcintire@webpros.com> - 1.0.0-2
- EA-13503: Build against ea-nginx version v1.31.3

* Tue Jun 23 2026 Cory McIntire <cory.mcintire@webpros.com> - 1.0.0-1
- EA-13470: Update ea-nginx-njs from v0.9.9 to v1.0.0

* Wed Jun 17 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.9.9-3
- EA-13466: Rebuild against ea-nginx 1.31.2

* Fri May 22 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.9.9-2
- EA-13448: Build against ea-nginx version v1.31.1

* Wed May 20 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 0.9.9-1
- EA-13442: Update ea-nginx-njs from v0.9.8 to v0.9.9 (CVE-2026-8711)

* Wed May 13 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.9.8-2
- EA-13436: Build against ea-nginx version v1.31.0

* Thu Apr 30 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 0.9.8-1
- EA-13420: Update ea-nginx-njs from v0.9.7 to v0.9.8

* Wed Apr 22 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 0.9.7-1
- EA-13415: Update ea-nginx-njs from v0.9.6 to v0.9.7

* Thu Apr 16 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.9.6-5
- EA-13411: Build against ea-nginx version v1.30.0

* Wed Apr 08 2026 EA4 Update Bot <cory.mcintire@webpros.com> - 0.9.6-4
- EA-13402: Build against ea-nginx version v1.29.8

* Tue Mar 31 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.9.6-3
- EA-13381: Build against ea-nginx version v1.29.7

* Tue Mar 10 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.9.6-2
- EA-13369: Build against ea-nginx version v1.29.6

* Tue Mar 03 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.9.6-1
- EA-13361: Update ea-nginx-njs from v0.9.5 to v0.9.6

* Wed Feb 04 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.9.5-2
- EA-13333: Build against ea-nginx version v1.29.5

* Tue Jan 13 2026 Cory McIntire <cory.mcintire@webpros.com> - 0.9.5-1
- EA-13313: Update ea-nginx-njs from v0.9.4 to v0.9.5

* Tue Dec 09 2025 Cory McIntire <cory.mcintire@webpros.com> - 0.9.4-2
- EA-13286: Build against ea-nginx version v1.29.4

* Wed Oct 29 2025 Cory McIntire <cory.mcintire@webpros.com> - 0.9.4-1
- EA-13244: Update ea-nginx-njs from v0.9.3 to v0.9.4

* Tue Oct 07 2025 Cory McIntire <cory.mcintire@webpros.com> - 0.9.3-1
- EA-13168: Update ea-nginx-njs from v0.9.1 to v0.9.3

* Wed Aug 13 2025 Dan Muey <daniel.muey@webpros.com> - 0.9.1-2
- EA-13069: Build against ea-nginx version v1.29.1

* Thu Jul 10 2025 Cory McIntire <cory.mcintire@webpros.com> - 0.9.1-1
- EA-13015: Update ea-nginx-njs from v0.9.0 to v0.9.1

* Mon May 05 2025 Cory McIntire <cory.mcintire@webpros.com> - 0.9.0-1
- EA-12846: Update ea-nginx-njs from v0.8.10 to v0.9.0

* Tue Apr 08 2025 Cory McIntire <cory.mcintire@webpros.com> - 0.8.10-1
- EA-12805: Update ea-nginx-njs from v0.8.9 to v0.8.10

* Tue Feb 11 2025 Cory McIntire <cory.mcintire@webpros.com> - 0.8.9-2
- EA-12703: Build against ea-nginx version v1.26.3

* Mon Jan 13 2025 Cory McIntire <cory@cpanel.net> - 0.8.9-1
- EA-12640: Update ea-nginx-njs from v0.8.8 to v0.8.9

* Tue Dec 10 2024 Cory McIntire <cory@cpanel.net> - 0.8.8-1
- EA-12605: Update ea-nginx-njs from v0.8.7 to v0.8.8

* Tue Oct 22 2024 Cory McIntire <cory@cpanel.net> - 0.8.7-1
- EA-12492: Update ea-nginx-njs from v0.8.6 to v0.8.7

* Tue Oct 01 2024 Cory McIntire <cory@cpanel.net> - 0.8.6-1
- EA-12441: Update ea-nginx-njs from v0.8.5 to v0.8.6

* Wed Aug 14 2024 Cory McIntire <cory@cpanel.net> - 0.8.5-2
- EA-12337: Build against ea-nginx version v1.26.2

* Mon Jul 01 2024 Cory McIntire <cory@cpanel.net> - 0.8.5-1
- EA-12243: Update ea-nginx-njs from v0.8.4 to v0.8.5

* Mon Jun 10 2024 Cory McIntire <cory@cpanel.net> - 0.8.4-3
- EA-12203: Build against ea-nginx version v1.26.1

* Tue Apr 23 2024 Cory McIntire <cory@cpanel.net> - 0.8.4-2
- EA-12112: Build against ea-nginx version v1.26.0

* Mon Apr 15 2024 Cory McIntire <cory@cpanel.net> - 0.8.4-1
- EA-12090: Update ea-nginx-njs from v0.8.3 to v0.8.4

* Wed Feb 14 2024 Cory McIntire <cory@cpanel.net> - 0.8.3-2
- EA-11973: Build against ea-nginx version v1.25.4

* Wed Feb 07 2024 Cory McIntire <cory@cpanel.net> - 0.8.3-1
- EA-11959: Update ea-nginx-njs from v0.8.2 to v0.8.3

* Thu Oct 26 2023 Cory McIntire <cory@cpanel.net> - 0.8.2-2
- EA-11772: Build against ea-nginx version v1.25.3

* Tue Oct 24 2023 Cory McIntire <cory@cpanel.net> - 0.8.2-1
- EA-11761: Update ea-nginx-njs from v0.8.1 to v0.8.2

* Fri Sep 15 2023 Cory McIntire <cory@cpanel.net> - 0.8.1-1
- EA-11685: Update ea-nginx-njs from v0.8.0 to v0.8.1

* Thu Aug 24 2023 Cory McIntire <cory@cpanel.net> - 0.8.0-2
- EA-11631: Build against ea-nginx version v1.25.2

* Fri Jul 07 2023 Cory McIntire <cory@cpanel.net> - 0.8.0-1
- EA-11537: Update ea-nginx-njs from v0.7.12 to v0.8.0

* Thu Jun 15 2023 Cory McIntire <cory@cpanel.net> - 0.7.12-2
- EA-11496: Build against ea-nginx version v1.25.1

* Wed Apr 12 2023 Cory McIntire <cory@cpanel.net> - 0.7.12-1
- EA-11351: Update ea-nginx-njs from v0.7.11 to v0.7.12

* Fri Mar 10 2023 Cory McIntire <cory@cpanel.net> - 0.7.11-1
- EA-11297: Update ea-nginx-njs from v0.7.10 to v0.7.11

* Fri Feb 10 2023 Cory McIntire <cory@cpanel.net> - 0.7.10-1
- EA-11224: Update ea-nginx-njs from v0.7.9 to v0.7.10

* Thu Nov 17 2022 Cory McIntire <cory@cpanel.net> - 0.7.9-1
- EA-11059: Update ea-nginx-njs from v0.7.8 to v0.7.9

* Thu Oct 27 2022 Cory McIntire <cory@cpanel.net> - 0.7.8-1
- EA-11017: Update ea-nginx-njs from v0.7.7 to v0.7.8

* Tue Aug 30 2022 Cory McIntire <cory@cpanel.net> - 0.7.7-1
- EA-10904: Update ea-nginx-njs from v0.7.6 to v0.7.7

* Tue Jul 19 2022 Cory McIntire <cory@cpanel.net> - 0.7.6-1
- EA-10836: Update ea-nginx-njs from v0.7.5 to v0.7.6

* Tue Jun 21 2022 Cory McIntire <cory@cpanel.net> - 0.7.5-1
- EA-10772: Update ea-nginx-njs from v0.7.4 to v0.7.5

* Thu May 26 2022 Cory McIntire <cory@cpanel.net> - 0.7.4-1
- EA-10737: Update ea-nginx-njs from v0.7.3 to v0.7.4

* Mon Apr 18 2022 Cory McIntire <cory@cpanel.net> - 0.7.3-1
- EA-10645: Update ea-nginx-njs from v0.7.2 to v0.7.3

* Thu Feb 24 2022 Daniel Muey <dan@cpanel.net> - 0.7.2-1
- ZC-9697: Initial version
