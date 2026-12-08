New-AzResourceGroup -Name rg-rbac-lab -Location eastus -Tag @{owner="gabriel"; env="lab"}
$upn = "test.reader@gabrielguardiolaicloud.onmicrosoft.com"
New-AzRoleAssignment -SignInName $upn -RoleDefinitionName Reader -ResourceGroupName rg-rbac-lab
Get-AzRoleAssignment -ResourceGroupName rg-rbac-lab | Select-object DisplayName, RoleDefinitionName, Scope
New-AzResourceLock -LockName no-delete -LockLevel CanNotDelete -ResourceGroupName rg-rbac-lab -Force
Remove-AzResourceGroup -Name rg-rbac-lab -Force # FAILS - lock works
Remove-AzResourceLock -LockName no-delete -ResourceGroupName rg-rbac-lab -Force
Remove-AzResourceGroup -Name rg-rbac-lab -Force