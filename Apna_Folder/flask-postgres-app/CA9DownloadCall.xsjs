//Import DS Auth Library
$.import("apple.gbi.xsauth.XSAuthDS", "DsAuthLib");
//Create Variable for DS Auth for simpler access
var DSLib = $.apple.gbi.xsauth.XSAuthDS.DsAuthLib;

/**
 * ---------------Prepare Excel---------------------
 */

function setHeaderToExportToExcel(fileName) {
	$.response.contentType = 'application/vnd.ms-excel;charset=utf-16le';
	$.response.headers.set("content-disposition","attachment; filename="+fileName+".xls");
	$.response.headers.set("access-control-allow-origin","*");
	$.response.status = $.net.http.OK;
}

function setHeaderToExportToExcelPayId(fileName,payId) {
	$.response.contentType = 'application/vnd.ms-excel;charset=utf-16le';
	$.response.headers.set("content-disposition","attachment; filename="+fileName+"-"+payId+".xls");
	$.response.headers.set("access-control-allow-origin","*");
	$.response.status = $.net.http.OK;
}

/* ----------------------------------------------- */


/* Method to make call from the '6' Series system to fetch data from the '9' Series System*/
function download9Call() { 
	var res ='';
	var env = DSLib.getEnivronment();
	var destination;
	var path = '';
	var cmd = '';
	var serviceName = '';
	var paymentId = '';
	var status = '';
	var salesOrg = '';
	var payKey = '';
	var custId = '';
	var ordReason = '';
	var poReason = '';
	var createdBy = '';
	var uploadDtFrom = '';
	var uploadDtTo = '';
	var approverId = '';
	var approveDtFrom = '';
	var approveDtTo = '';
	var referBillingDoc= '';
	var referCmrId = '';
	var referCmID = '';
	var resellerAppHqId= '';
	var resellerSapId= '';
	var soldToAppHqId= '';
	var cmrID = '';
	var soldToNo='';
	var salesDist = '';
	var billDateFrom = '';
	var billDateTo = '';
	var type = '';
	var actionPerformedBy = '';
	var dateFrom = '';
	var dateTo = '';
	var billingDoc = '';
	var currency = '';
	var rebReference = '';
	
	
	cmd = $.request.parameters.get('cmd');
	$.trace.error("cmd: " + cmd);
	serviceName = $.request.parameters.get('serviceName');
	$.trace.error("serviceName: " + serviceName);
	paymentId =  $.request.parameters.get('paymentId');
	$.trace.error("paymentId: " + paymentId);
	status =  $.request.parameters.get('status');
	$.trace.error("status: " + status);
	salesOrg =  $.request.parameters.get('salesOrg');
	$.trace.error("salesOrg: " + salesOrg);
	payKey =  $.request.parameters.get('payKey');
	$.trace.error("payKey: " + payKey);
	custId =  $.request.parameters.get('custId');
	$.trace.error("custId: " + custId);
	ordReason = $.request.parameters.get('ordReason');
	$.trace.error("ORD_REASON:  " + ordReason);
	poReason = $.request.parameters.get('poReason');
	$.trace.error("PO_REASON:  " + poReason);
	status = $.request.parameters.get('status');
	$.trace.error("STATUS:  " + status);
	createdBy = $.request.parameters.get('createdBy');
	$.trace.error("CREATED_BY:  " + createdBy);
	uploadDtFrom = $.request.parameters.get('uploadDtFrom');
	$.trace.error("UPLOAD_DT_FROM:  " + uploadDtFrom);
	uploadDtTo = $.request.parameters.get('uploadDtTo');
	$.trace.error("UPLOAD_DT_TO:  " + uploadDtTo);
	approverId = $.request.parameters.get('approverId');
	$.trace.error("APPROVER_ID:  " + approverId);
	approveDtFrom = $.request.parameters.get('approveDtFrom');
	$.trace.error("APPROVER_DT_FROM:  " + approveDtFrom);
	approveDtTo = $.request.parameters.get('approveDtTo');
	$.trace.error("APPROVER_DT_TO:  " + approveDtTo);
	referBillingDoc = $.request.parameters.get('referBillingDoc');
	$.trace.error("REFERENCE_BILLING_DOC:  " + referBillingDoc);
	referCmrId = $.request.parameters.get('referCmrId');
	$.trace.error("REFERENCE_CMR_ID:  " + referCmrId);
	referCmID = $.request.parameters.get('referCmID');
	$.trace.error("REFERENCE_CM_ID:  " + referCmID);
	resellerAppHqId = $.request.parameters.get('resellerAppHqId');
	$.trace.error("RESELLER_APP_HQ_ID:  " + resellerAppHqId);
	resellerSapId = $.request.parameters.get('resellerSapId');
	$.trace.error("RESELLER_SAP_ID:  " + resellerSapId);
	soldToAppHqId = $.request.parameters.get('soldToAppHqId');
	$.trace.error("SOLD_TO_APP_HQ_ID:  " + soldToAppHqId);
	soldToAppHqId = $.request.parameters.get('soldToAppHqId');
	$.trace.error("SOLD_TO_APP_HQ_ID:  " + soldToAppHqId);
	cmrID = $.request.parameters.get('cmrID');
	$.trace.error("CMR_ID:  " + cmrID);
	soldToNo = $.request.parameters.get('soldToNo');
	$.trace.error("SOLD_TO_NO:  " + soldToNo);
	salesOrg = $.request.parameters.get('salesOrg');
	$.trace.error("SALES_ORG::  " + salesOrg);
	salesDist = $.request.parameters.get('salesDist');
	$.trace.error("SALES_DISTRICT::  " + salesDist);
	billDateFrom = $.request.parameters.get('billDateFrom');
	$.trace.error("BILL_DT_FROM::  " + billDateFrom);
	billDateTo = $.request.parameters.get('billDateTo');
	$.trace.error("BILL_DT_TO::  " + billDateTo);
	type = $.request.parameters.get('type');
	$.trace.error("TYPE::  " + type);
	actionPerformedBy = $.request.parameters.get('actionPerformedBy');
	$.trace.error("ACTION_PERFORMED_BY:  " + actionPerformedBy);
	dateFrom = $.request.parameters.get('dateFrom');
	$.trace.error("DATE_FROM:  " + dateFrom);
	dateTo = $.request.parameters.get('dateTo');
	$.trace.error("DATE_TO:  " + dateTo);
	billingDoc = $.request.parameters.get('billingDoc');
	$.trace.error("BILLING_DOC:  " + billingDoc);
	//currency param added in PROC
	currency = $.request.parameters.get('currency');
	$.trace.error("CURRENCY::  " + currency);
	rebReference = $.request.parameters.get('rebReference');
	$.trace.error("REB_REFERENCE:  " + rebReference);

	try {
		//	var dsGroups = 	DSLib.getUserGroups('CA');
		//	$.trace.error("jsonData------ " + jsonData);
		//	var jsonObj = JSON.parse(jsonData);
		//	var serviceName = jsonObj.SERVICE_NAME;
		//	$.trace.error("service_name:  " + serviceName);
		if(env === "DN6"){
			destination = $.net.http.readDestination("apple.gbi.finance.ca.ca_Service", "DN9");
		}
		else if(env === "QN6"){
			destination = $.net.http.readDestination("apple.gbi.finance.ca.ca_Service", "QN9");
		}
		else if (env === "PN6"){
			destination = $.net.http.readDestination("apple.gbi.finance.ca.ca_Service", "PN9");
		}
		
		//destination = $.net.http.readDestination("apple.gbi.finance.ca.ca_Service", "DN9");
		path = '/'+serviceName+".xsjs"+'?'+'cmd='+cmd+'&paymentId='+paymentId+'&status='+status+'&salesOrg='+salesOrg+'&payKey='+payKey+
		'&custId='+custId+'&ordReason='+ordReason+'&poReason='+poReason+'&createdBy='+createdBy+'&uploadDtFrom='+uploadDtFrom+'&uploadDtTo='+uploadDtTo+'&approverId='+approverId+
		'&approveDtFrom='+approveDtFrom+'&approveDtTo='+approveDtTo+'&referBillingDoc='+referBillingDoc+'&referCmrId='+referCmrId+'&referCmID='+referCmID+'&resellerAppHqId='+resellerAppHqId+
		'&resellerSapId='+resellerSapId+'&soldToAppHqId='+soldToAppHqId+'&cmrID='+cmrID+'&soldToNo='+soldToNo+'&salesDist='+salesDist+'&billDateFrom='+billDateFrom+'&billDateTo='+billDateTo+
		'&type='+type+'&actionPerformedBy='+actionPerformedBy+'&dateFrom='+dateFrom+'&dateTo='+dateTo+'&billingDoc='+billingDoc+"&currency="+currency+"&rebReference="+rebReference;

		//	path = '/'+serviceName+".xsjs"+'?'+'cmd='+cmd+'&paymentId='+paymentId+'&status='+status;

		$.trace.error("path: " + path);
		var client = new $.net.http.Client();
		var req = new $.net.http.Request($.net.http.GET, path);
		req.headers.set('Content-Type','application/x-www-form-urlencoded');
		//	req.setBody(jsondata);
		//	req.setBody('start DN6DATA::'+data+dsGroups+env+'::end DN6DATA');
		res = client.request(req, destination).getResponse();
		$.trace.error("Response from DN9 Status -----------> " + res.body.asString());

	} catch (e) {
		$.trace.error("Error in DN9 Call " + e);
		return "error:" + e;
	}

	$.response.setBody(res.body.asString());
	if(cmd === "initDispDownload"){
		setHeaderToExportToExcel("SIMULATION_INITIAL_LOAD"); 
	}else if(cmd === "salesOrgDispDownload"){
		setHeaderToExportToExcel("SIMULATION_SALESORG_LOAD");
	}else if(cmd === "paymentRefDispDownload"){
		setHeaderToExportToExcelPayId("SIMULATION_PAYMENTREF_LOAD",paymentId); 
	}else if(cmd === "invoiceDispDownload"){
		setHeaderToExportToExcel("SIMULATION_INVOICE_LOAD");
	}else if(cmd === "approvalInitDispDownload"){
		setHeaderToExportToExcel("APPROVAL_INITIAL_LOAD"); 
	}else if(cmd === "approvalSalesOrgDisp"){
		setHeaderToExportToExcel("APPROVAL_SALESORG_LOAD"); 
	}else if(cmd === "approvalPaymentRefDisp"){
		setHeaderToExportToExcel("APPROVAL_PAYMENTREF_LOAD"); 
	}else if(cmd === "approverInvoiceDisp"){
		setHeaderToExportToExcel("APPROVAL_INVOICE_LOAD"); 
	}else if(cmd === "initWorklistDownload"){
			setHeaderToExportToExcel("WORKLIST_INITIAL_LOAD"); 
	}else if(cmd === "wipSrchDownload"){
		setHeaderToExportToExcel("WIP_OVERVIEW_SEARCH_LOAD"); 
	}else if(cmd === "initSAPDownload"){
		setHeaderToExportToExcel("SAP_INITIAL_LOAD"); 
	}else if(cmd === "salesOrgSAPDownload"){
		setHeaderToExportToExcel("SAP_SALESORG_LOAD"); 
	}else if(cmd === "cmrSAPDownload"){
		setHeaderToExportToExcel("SAP_PAYMENREF_LOAD"); 
	}else if(cmd === "creditDebitSAPDownload"){
		setHeaderToExportToExcel("SAP_INVOICE_LOAD"); 
	}else if(cmd === "weekSummReportDownload"){
		setHeaderToExportToExcel("WEEKLY_SUMMARY_REPORT"); 
	}else if(cmd === "weekProdReportDownload"){
		setHeaderToExportToExcel("WEEKLY_PROD_REPORT"); 
	}else if(cmd === "weekLineReportDownload"){
		setHeaderToExportToExcel("WEEKLY_LINEITEM_REPORT"); 
	}else if(cmd === "auditTrailDownload"){
		setHeaderToExportToExcel("AUDIT_TRAIL_REPORT"); 
	}else if(cmd === "paymentReportDownload"){
		setHeaderToExportToExcel("PAYMENT_REPORT"); 
	}else if(cmd === "RMAReportDownload"){
		setHeaderToExportToExcel("RMA_REPORT"); 
	}else if(cmd === "salesOrgWrklistDownload"){
		setHeaderToExportToExcel("WORKLIST_SENT_TO_SAP_SALESORG_LOAD"); 
	}else if(cmd === "payRefWrklistDownload"){
		setHeaderToExportToExcel("WORKLIST_SENT_TO_SAP_PAYMENTREF_LOAD"); 
	}else if(cmd === "invoiceWrklistDownload"){
		setHeaderToExportToExcel("WORKLIST_SENT_TO_SAP_INVOICE_LOAD"); 
	}else if(cmd === "salesOrgWorklistDownload"){
		setHeaderToExportToExcel("WORKLIST_FAILED_SALESORG_LOAD"); 
	}else if(cmd === "payRefWorklistDownload"){
		setHeaderToExportToExcel("WORKLIST_FAILED_PAYMENTREF_LOAD"); 
	}else if(cmd === "invoiceWorklistDownload"){
		setHeaderToExportToExcel("WORKLIST_FAILED_INVOICE_LOAD"); 
	}

}

function processRequest() {
	download9Call();

//	if ($.request.body) {
//	var jsonParam = $.request.body.asString();
//	$.trace.error("PostJSONParam: " + JSON.stringify(jsonParam));
//	download9Call(jsonParam);
//	}
}

processRequest();
