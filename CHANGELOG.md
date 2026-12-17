
# Change Log
All notable changes to this project will be documented in this file.
 
The format is based on [Keep a Changelog](http://keepachangelog.com/)
and this project adheres to [Semantic Versioning](http://semver.org/).

## [0.3.3] - 2026-12-17

* feature:
    * adding attribute and method collision test in add_model
    * adding syntax warnings
    * fix contraints on None values (issue #16)
    * fix hints for python 3.12 and 3.13

## [0.3.2] - 2026-11-17

* feature:
    * add function get_my_model() with path
    * add function add_to_model() with path
    * add function remove_from_model() with path
    * add Sfilter reduce() function
    * add Sfilter Operator.IGNORE, Operator.FALSE

* internal
    * Remove Model Object
 
## [0.3.1] - 2026-10-07

feature:
  * remove mandatory default with require=True

## [0.3.0] - 2026-09-25

* BREAKING CHANGE:
  * function signature of transform=, contraint=, contraints= has change to (object, value, old_value)

## [0.2.11] - 2026-09-23

* internal
  * fix pypi bug on version name (a space at the end of the 0.2.10)
  
## [0.2.10] - 2026-09-23

* internal
  * fix pypi bug on version name (a space at the end of the 0.2.9)

## [0.2.9] - 2026-09-23

* internal
  * fix python matrix version bug in CI
* Doc
  * update README for events and set=

## [0.2.8] - 2026-09-21

* Feature
  * add selector to listen in set= options. to avoid redoing computation
  * set= field are automaticaly added into "!save" view by default
* BREAKING CHANGE 
  * required= field must be with a default=

## [0.2.7] - 2026-09-18

* Fix :
  * Bug compute_value on list / tuple return allways changed

## [0.2.6] - 2026-09-17

* Fix :
  * bug fix empty selector issues on Dict
* Internal :
  * refactoring ACLs, Adding base for futur Model class
  * moving github actions to uv
  * matrix python test on branch main for CI/CD
  
## [0.2.5] - 2026-08-24

* Fix :
  * bug fix SFilter doenst use __json_encode__

## [0.2.4] - 2026-07-10

* Feature :
  * Adding SFilter() for filtering
* Deprecated :
  * ```match()``` function ( see SFilter() )

## [0.2.3] - 2026-07-02

* Fix :
  * list modification rollback issues

## [0.2.2] - 2026-06-18

* Feature
  * Adding ACL() (used by Email and Url types)
  * Adding extendted types Url() and Email() types
* Doc
  * Addinc uv documentation
* Internal
  * Adding Filter() and tests for Filter 

## [0.2.1] - 2026-06-05

* Feature
  * changing meta information on types with a list
  * changing get_schema structure
* Internal
  * Adding tests to improve coverage
  
## [0.2.0] - 2026-06-01
 
## [0.2.0] - 2026-06-01

* Fix :
* Feature : 
  * default option can now have function
* Internal (probably breaking change):
  * Refactoring set() function and all internal process
  * Refactoring check() function
  * Refactoring event management (sources from event are actually ignored)

## [0.1.2] - 2026-04-28

* Fix :
  * transform in List/Dict/Tuples not applied
  * json_encode for soecific types in List/Tuple not correctly applyed
* Feature : 
  * Adding base64 decode try for Bytes()
* Internal :
  * Adding tests for Dict


## [0.1.1] - 2026-04-13

* Adding get_encoded() method

## [0.1.0] - 2026-04-08

* remove typing_extentions requirements
* minimize Human errors
  * change in= to enum= in kwargs options (BREAKING CHANGE)
  * prevent using method or attributes as key for Dict
  * add Kparse
  * Adding toolbox for annotation checker on some calls
* Fix
  * fix bug copy List
  * fix kwargs option bugs for rights (default must be None)
  * fix Error str display more user friendly
* Feature
  * Adding Ipaddress extension of Ip
* Doc
  * Nothing new

## [0.0.9] - 2026-03-27

* Improving $and and $or match

## [0.0.8] - 2026-03-11
  
* New features
    * rights permission loop fix
    * sphinx documentation (see docs/ and https://stricto.readthedocs.io/en/latest/ )
    * change Datetime to avoid microseconds
    * Error refactoring
* 
## [0.0.7] - 2025-11-24
  
* New features
    * rights enable()/disable()/get_permissions_status()
    * meta informations with get_current_meta()

## [0.0.6] - 2025-08-05
  
* New features
    * patch()
    * match()
    * rights()

## [0.0.5] - 2024-08-13
  
* New features
    * Schema extraction - get_schema()
    * Views - get_view()
    * Extend type (with Bytes and DateTime type)

## [0.0.4] - 2024-07-12
  
* New features
    * select()
        rfc 9535
    * can_read / can_modify
    * event handling (see trigg() method )
* tons of bugs fix

## [0.0.3] - 2024-05-16
  
* Adding Tuples()

## [0.0.2] - 2024-05-16
  
Here is the first version available on pypi

### Added

### Changed

### Fixed
