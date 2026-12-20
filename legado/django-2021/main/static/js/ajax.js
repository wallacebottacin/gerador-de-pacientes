$(document).ready(function(){
    // Your code here.
    $("#gerar").click(function(){
        var data = {
                    'id_AGE': $('.id_AGE').find('option:selected').val(),
                    'id_DISEASE': $('.id_DISEASE').find('option:selected').val()
                    };              
        
    	$.ajax({
    		url: '',
    		type: "GET",          
    		data:data,
    		success: function(response){
    			 
                 $("#RANDOM_PATIENT").html(response.RANDOM_PATIENT)
                 $("#RANDOM_CLINICAL_SITUATION").html(response.RANDOM_CLINICAL_SITUATION)
                 $("#RANDOM_COMPLAINT").html(response.RANDOM_COMPLAINT)
                 $("#RANDOM_MEDICAL_EXPERIENCE").html(response.RANDOM_MEDICAL_EXPERIENCE)
                 $("#RANDOM_OTHER").html(response.RANDOM_OTHER)

    		}		
    		
    	});
    });


      
});